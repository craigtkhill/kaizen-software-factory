import ast
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from xml.sax.saxutils import escape

CHAR_WIDTH = 7.5
LINE_HEIGHT = 17
GAP = 44
COLUMN_GAP = 40
EMPTY = 24
LANE = 34
FRAME_PAD = 16
FRAME_LABEL = 24
MARGIN = 40


@dataclass(eq=False)
class Node:
    label: str
    diamond: bool = False
    terminal: bool = False
    x: float = 0
    y: float = 0

    @property
    def lines(self) -> list[str]:
        return textwrap.wrap(self.label, 26)

    @property
    def width(self) -> float:
        text = max(len(line) for line in self.lines) * CHAR_WIDTH
        return text * 1.5 + 30 if self.diamond else text + 30

    @property
    def height(self) -> float:
        return len(self.lines) * LINE_HEIGHT + (36 if self.diamond else 18)


@dataclass(eq=False)
class Seq:
    """Steps stacked top to bottom, centred in one column."""

    items: list = field(default_factory=list)
    cx: float = 0


@dataclass(eq=False)
class Columns:
    """An optional diamond above columns side by side. A loop keeps a lane on its right for the back edge."""

    head: Node | None
    columns: list[Seq]
    lane: bool = False
    lane_x: float = 0


@dataclass(eq=False)
class Frame:
    """A box around one loop or one workflow."""

    label: str
    body: Seq
    title: bool = False
    box: tuple[float, float, float, float] = (0, 0, 0, 0)


@dataclass(eq=False)
class Edge:
    source: Node
    target: Node
    label: str
    via: Seq | None = None
    loop: Columns | None = None


Exit = tuple[Node, str, Seq | None]


def size(item) -> tuple[float, float]:
    if isinstance(item, Node):
        return item.width, item.height
    if isinstance(item, Seq):
        sizes = [size(i) for i in item.items]
        return max((w for w, _ in sizes), default=EMPTY), sum(h for _, h in sizes) + GAP * max(len(sizes) - 1, 0)
    if isinstance(item, Columns):
        sizes = [size(c) for c in item.columns]
        width = sum(w for w, _ in sizes) + COLUMN_GAP * (len(sizes) - 1)
        head_width, head_height = (item.head.width, item.head.height + GAP) if item.head else (0, 0)
        return max(width, head_width) + (LANE if item.lane else 0), head_height + max(h for _, h in sizes)
    width, height = size(item.body)
    return width + 2 * FRAME_PAD, height + 2 * FRAME_PAD + FRAME_LABEL


def place(item, left: float, top: float) -> None:
    width, height = size(item)
    if isinstance(item, Node):
        item.x, item.y = left + width / 2, top
    elif isinstance(item, Seq):
        item.cx = left + width / 2
        for child in item.items:
            place(child, item.cx - size(child)[0] / 2, top)
            top += size(child)[1] + GAP
    elif isinstance(item, Columns):
        inner = width - (LANE if item.lane else 0)
        item.lane_x = left + inner + LANE / 2
        if item.head:
            place(item.head, left + (inner - item.head.width) / 2, top)
            top += item.head.height + GAP
        sizes = [size(c) for c in item.columns]
        x = left + (inner - sum(w for w, _ in sizes) - COLUMN_GAP * (len(sizes) - 1)) / 2
        for column, (column_width, _) in zip(item.columns, sizes):
            place(column, x, top)
            x += column_width + COLUMN_GAP
    else:
        item.box = (left, top, width, height)
        place(item.body, left + FRAME_PAD, top + FRAME_PAD + FRAME_LABEL)


def frames(item) -> list[Frame]:
    if isinstance(item, Seq):
        return [f for child in item.items for f in frames(child)]
    if isinstance(item, Columns):
        return [f for column in item.columns for f in frames(column)]
    if isinstance(item, Frame):
        return [item] + frames(item.body)
    return []


class Diagram:
    def __init__(self) -> None:
        self.nodes: list[Node] = []
        self.edges: list[Edge] = []
        self.questions: dict[str, str] = {}
        self.options: dict[str, list[str]] = {}
        self.breaks: list[list[Exit]] = []
        self.returns: list[list[Exit]] = []
        self.functions: dict[str, ast.FunctionDef] = {}
        self.root = Columns(None, [])

    def add(self, seq: Seq, label: str, diamond: bool = False, terminal: bool = False) -> Node:
        node = Node(label, diamond, terminal)
        self.nodes.append(node)
        if seq is not None:
            seq.items.append(node)
        return node

    def link(self, exits: list[Exit], target: Node) -> None:
        for source, label, via in exits:
            self.edges.append(Edge(source, target, label, via))

    def link_back(self, exits: list[Exit], target: Node, loop: Columns) -> None:
        for source, label, _ in exits:
            self.edges.append(Edge(source, target, label, loop=loop))

    def fill(self, seq: Seq, statements: list[ast.stmt], exits: list[Exit]) -> list[Exit]:
        for statement in statements:
            exits = self.statement(statement, exits, seq)
        return exits

    def statement(self, statement: ast.stmt, exits: list[Exit], seq: Seq) -> list[Exit]:
        if isinstance(statement, ast.Expr) and call_name(statement.value) == "run_skill":
            box = self.add(seq, first_argument(statement.value))
            self.link(exits, box)
            return [(box, "", None)]
        if isinstance(statement, ast.Assign) and call_name(statement.value) == "ask_user":
            self.questions[statement.targets[0].id] = first_argument(statement.value)
            if len(statement.value.args) > 1:
                self.options[statement.targets[0].id] = [option.value for option in statement.value.args[1].elts]
            return exits
        if isinstance(statement, ast.If):
            return self.branch(statement, exits, seq)
        if isinstance(statement, ast.While):
            return self.loop(statement, exits, seq)
        if isinstance(statement, ast.For):
            return self.each(statement, exits, seq)
        if isinstance(statement, ast.With) and call_name(statement.items[0].context_expr) == "loop":
            name, pace = (a.value for a in statement.items[0].context_expr.args)
            frame = Frame(f"{name} · {pace}", Seq())
            seq.items.append(frame)
            return self.fill(frame.body, statement.body, exits)
        if isinstance(statement, ast.Break):
            self.breaks[-1].extend(exits)
            return []
        if isinstance(statement, ast.Return) and self.returns:
            self.returns[-1].extend(exits)
            return []
        calls = [call_name(node) for node in ast.walk(statement)]
        for name in reversed([name for name in calls if name in self.functions]):  # innermost call runs first
            self.returns.append([])
            exits = self.fill(seq, self.functions[name].body, exits)
            exits += self.returns.pop()
        return exits

    def cases(self, statement: ast.If) -> tuple[list[tuple[str, list[ast.stmt]]], str | None]:
        """The if, each elif on the same answer, and the else: one exit each from one diamond."""
        asked_of = getattr(getattr(statement.test, "left", None), "id", None)
        label, then_edge, else_edge = self.condition(statement.test)
        cases = [(then_edge, statement.body)]
        while asked_of and len(statement.orelse) == 1 and isinstance(statement.orelse[0], ast.If):
            following = statement.orelse[0]
            if getattr(getattr(following.test, "left", None), "id", None) != asked_of:
                break
            statement = following
            cases.append((self.condition(statement.test)[1], statement.body))
        rest = [option for option in self.options.get(asked_of, []) if option not in [edge for edge, _ in cases]]
        cases.append((rest[0] if len(rest) == 1 else else_edge, statement.orelse))
        return cases, label

    def branch(self, statement: ast.If, exits: list[Exit], seq: Seq) -> list[Exit]:
        cases, label = self.cases(statement)
        diamond = self.add(None, label, diamond=True)
        self.link(exits, diamond)
        columns = Columns(diamond, [])
        seq.items.append(columns)
        out = []
        for edge, body in cases:
            column = Seq()
            columns.columns.append(column)
            out += self.fill(column, body, [(diamond, edge, column)])
        return out

    def loop(self, statement: ast.While, exits: list[Exit], seq: Seq) -> list[Exit]:
        test = without_yolo(statement.test)
        if isinstance(test, ast.Constant):  # while True: the body runs, then goes back to its first step
            body = Seq()
            loop = Columns(None, [body], lane=True)
            seq.items.append(loop)
            first = len(self.nodes)
            self.breaks.append([])
            self.link_back(self.fill(body, statement.body, exits), self.nodes[first], loop)
            return self.breaks.pop()
        if isinstance(test, (ast.Compare, ast.NamedExpr)):
            ends = "blank"
            if isinstance(test, ast.Compare):
                test, ends = test.left, test.comparators[0].value
            label, again = first_argument(test.value), "answer"
            self.questions[test.target.id] = label
        else:
            label, again, ends = self.condition(test)
        return self.repeat(label, again, ends, statement.body, exits, seq)

    def each(self, statement: ast.For, exits: list[Exit], seq: Seq) -> list[Exit]:
        return self.repeat(f"next {statement.target.id}?", "yes", "no", statement.body, exits, seq)

    def repeat(self, label: str, again: str, ends: str, statements: list[ast.stmt], exits: list[Exit], seq: Seq) -> list[Exit]:
        """A loop with a diamond: the exit column on the left, the body on the right, the back edge in the lane."""
        diamond = self.add(None, label, diamond=True)
        self.link(exits, diamond)
        out, body = Seq(), Seq()
        loop = Columns(diamond, [out, body], lane=True)
        seq.items.append(loop)
        self.breaks.append([])
        self.link_back(self.fill(body, statements, [(diamond, again, body)]), diamond, loop)
        return [(diamond, ends, out)] + self.breaks.pop()

    def condition(self, test: ast.expr) -> tuple[str, str, str]:
        if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
            label, then_edge, else_edge = self.condition(test.operand)
            return label, else_edge, then_edge
        if call_name(test) == "check_if":
            return first_argument(test), "yes", "no"
        return self.questions[test.left.id], test.comparators[0].value, "otherwise"

    def mode(self, name: str, statements: list[ast.stmt]) -> None:
        """One workflow: its own panel, with its own start and end."""
        panel = Frame(name, Seq(), title=True)
        self.root.columns.append(Seq([panel]))
        start = self.add(panel.body, "start", terminal=True)
        exits = self.fill(panel.body, statements, [(start, "", None)])
        self.link(exits, self.add(panel.body, "end", terminal=True))

    def svg(self) -> str:
        width, height = size(self.root)
        place(self.root, MARGIN, MARGIN)
        width, height = width + 2 * MARGIN, height + 2 * MARGIN
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" font-family="sans-serif" font-size="13">',
            '<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">'
            '<path d="M0,0 L10,4 L0,8 z" fill="#555"/></marker></defs>',
            f'<rect width="{width:.0f}" height="{height:.0f}" fill="white"/>',
        ]
        parts += [frame_svg(frame) for frame in frames(self.root)]
        parts += [edge_svg(edge) for edge in self.edges]
        parts += [node_svg(node) for node in self.nodes]
        parts.append("</svg>")
        return "\n".join(parts)


def frame_svg(frame: Frame) -> str:
    left, top, width, height = frame.box
    stroke, text = ("#777", ' font-size="16" font-weight="bold" fill="#333"') if frame.title else ("#aaa", ' fill="#777"')
    return (
        f'<rect x="{left}" y="{top}" width="{width}" height="{height}" rx="12" fill="none" stroke="{stroke}" stroke-width="1.5"/>'
        f'<text x="{left + 10}" y="{top + 17}"{text} stroke="white" stroke-width="4" paint-order="stroke">{escape(frame.label)}</text>'
    )


def node_svg(node: Node) -> str:
    half_width, half_height = node.width / 2, node.height / 2
    cx, cy = node.x, node.y + half_height
    if node.diamond:
        shape = f'<polygon points="{cx},{cy - half_height} {cx + half_width},{cy} {cx},{cy + half_height} {cx - half_width},{cy}" fill="#fff4d6" stroke="#b8860b"/>'
    elif node.terminal:
        shape = f'<rect x="{cx - half_width}" y="{cy - half_height}" width="{node.width}" height="{node.height}" rx="{half_height}" fill="#e3f4e8" stroke="#3b7d4f"/>'
    else:
        shape = f'<rect x="{cx - half_width}" y="{cy - half_height}" width="{node.width}" height="{node.height}" rx="6" fill="#e8f0fe" stroke="#4a6fa5"/>'
    top = cy - (len(node.lines) - 1) * LINE_HEIGHT / 2
    text = "".join(
        f'<text x="{cx}" y="{top + i * LINE_HEIGHT + 4}" text-anchor="middle" fill="#222">{escape(line)}</text>'
        for i, line in enumerate(node.lines)
    )
    return shape + text


def edge_svg(edge: Edge) -> str:
    source, target = edge.source, edge.target
    x1, y1 = source.x, source.y + source.height
    if edge.loop:  # back edge: down, right to the loop's lane, up, and into the right side of the target
        x2, y2 = target.x + target.width / 2, target.y + target.height / 2
        lane = edge.loop.lane_x
        path = f"M{x1},{y1} L{x1},{y1 + 14} L{lane},{y1 + 14} L{lane},{y2} L{x2},{y2}"
        label_x, label_y = lane - 8 - len(edge.label) * CHAR_WIDTH / 2, y1 + 10  # ends at its own lane: labels from one node stay apart
    else:  # forward edge: into its column, down the column, across to the target
        x2, y2 = target.x, target.y
        via = edge.via.cx if edge.via else x1
        if y2 - y1 <= GAP + 1:
            path = f"M{x1},{y1} C{x1},{y1 + GAP / 2} {x2},{y2 - GAP / 2} {x2},{y2}"
        else:
            bend = f"C{x1},{y1 + 12} {via},{y1 + 8} {via},{y1 + 22} " if via != x1 else ""
            path = f"M{x1},{y1} {bend}L{via},{y2 - 16} L{x2},{y2 - 16} L{x2},{y2}"
        label_x, label_y = (x1 + via) / 2 if via != x1 else (x1 + x2) / 2, y1 + 18
    line = f'<path d="{path}" fill="none" stroke="#555" marker-end="url(#arrow)"/>'
    if not edge.label:
        return line
    label = f'<text x="{label_x}" y="{label_y}" text-anchor="middle" fill="#555" stroke="white" stroke-width="4" paint-order="stroke">{escape(edge.label)}</text>'
    return line + label


def call_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return node.func.id
    return None


def first_argument(call: ast.Call) -> str:
    argument = call.args[0]
    if isinstance(argument, ast.JoinedStr):
        return "".join(part.value for part in argument.values if isinstance(part, ast.Constant)).strip()
    return argument.value


def without_yolo(test: ast.expr) -> ast.expr:
    """Drop `not yolo and`: yolo skips the user, the diagram shows the steps with a user."""
    if isinstance(test, ast.BoolOp):
        rest = [v for v in test.values if ast.unparse(v) != "not yolo"]
        return rest[0] if len(rest) == 1 else ast.BoolOp(test.op, rest)
    return test


def build(source: Path) -> Diagram:
    """One workflow file becomes one panel. Helpers come from shared.py in the same folder."""
    diagram = Diagram()
    diagram.functions = {  # helpers with steps or loops are drawn in place of their call
        s.name: s
        for s in ast.parse((source.parent / "shared.py").read_text()).body
        if isinstance(s, ast.FunctionDef)
        and any(isinstance(n, ast.While) or call_name(n) in ("run_skill", "ask_user") for n in ast.walk(s))
    }
    statements = [s for s in ast.parse(source.read_text()).body if not isinstance(s, ast.ImportFrom)]
    diagram.mode(f"/{source.stem}", statements)
    return diagram


def workflows(folder: Path) -> list[Path]:
    return sorted(path for path in folder.glob("*.py") if path.name != "shared.py")


if __name__ == "__main__":
    for source in workflows(Path(sys.argv[1])):
        source.with_suffix(".svg").write_text(build(source).svg())
