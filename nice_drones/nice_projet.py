from nicegui import ui


@ui.page("/")
def page():
    ui.page_title("Accueil")
    ui.label("I love tuna and peaches !")


@ui.page("/capteurs")
def capteurs():
    ui.page_title("capteurs")
    ui.label("page de capteurs de thon (et de pêches)")


ui.run()