from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable, Static
from pyfiglet import Figlet


class QuestLogApp(App):
    CSS_PATH = "app.tcss" # ! Caminho do CSS
    TITLE = "Quest Log"

    BINDINGS = [
        ("ctrl+x", "quit", "Sair"),
        ("a", "add_entry", "Adicionar"),
        ("d", "delete_entry", "Apagar"),
        ("r", "random_pick", "Random"),
        ("e", "edit_entry", "Editar"),
    ]

    def compose(self) -> ComposeResult:
        figlet = Figlet(font="slant")
        title = figlet.renderText('Quest Log')

        yield Header()
        yield Static(title, id="title")
        yield DataTable(id="backlog_table")
        yield Footer()

    def on_mount(self) -> None:
        table = self.query_one("#backlog_table", DataTable)

        table.cursor_type = "row"
        table.zebra_stripes = True

        table.add_columns("Título", "Tipo", "Estado", "Progresso", "Rating")
        self.entries = []
        
        for entry in self.entries:
            table.add_row(*entry)

    def action_add_entry(self) -> None:
        self.notify("Adicionar entrada ainda não implementado.")

    def action_delete_entry(self) -> None:
        self.notify("Apagar entrada ainda não implementado.")

    def action_random_pick(self) -> None:
        self.notify("Random pick ainda não implementado.")

    def action_edit_entry(self) -> None:
        self.notify("Editar entrada ainda não implementado.")

if __name__ == "__main__":
    app = QuestLogApp()
    app.run()