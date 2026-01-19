#bibliotecas
from kivy.app import App
from kivy.lang import Builder

#importação interna
import router

class MainApp(App):
    def build(self):
        # Carrega os KV das telas
        Builder.load_file('Views\PaginaInicial\PaginaInicial.kv')
        Builder.load_file('Views\LoginAluno\LoginAluno.kv')
        # Inicializa o Router
        return router.init_router()

    
if __name__ == '__main__':
    MainApp().run()

