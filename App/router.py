#bibliotecas
from kivy.uix.screenmanager import ScreenManager, FadeTransition

#telas
from Views.PaginaInicial.PaginaIncial import PaginaInicial
from Views.LoginAluno.LoginAluno import LoginAluno

#Função para inicializar o Router
def init_router():
    #Cria o Router
    router = ScreenManager(transition=FadeTransition())

    #Adiciona telas ao Router
    router.add_widget(PaginaInicial(name='inicio'))
    router.add_widget(LoginAluno(name='login_aluno'))

    #Define a tela inicial
    router.current = "inicio"

    #Retorna o Router inicializado
    return router