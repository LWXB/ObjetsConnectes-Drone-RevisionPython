from nicegui import ui

with ui.header():
    ui.label("Test de bienvenue")

with ui.row():
    with ui.card():
        ui.label("Luminosité : ")
        ui.slider(min=0, max=100, value=50)

    with ui.card():
        ui.slider(min=0, max=100, value=50)

with ui.footer():
    ui.label("Glory to piracy !")
ui.run()