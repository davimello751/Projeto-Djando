import html
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse('''
    <h1>Bem-vindo ao Sistema Institucional</h1>
    <p>Este é um sistema institucional desenvolvido para fins acadêmicos.</p>
                        
    <h2>Menu de Navegação</h2>
    <ul>
        <li><a href="/pagina1/">Página Interna</a></li>
        <li><a href="/sobre/">Sobre</a></li>
        <li><a href="/projetos/">Projetos</a></li>
        <li><a href="/contato/">Contato</a></li>
    </ul>
    ''')

def pagina_interna(request):
    return HttpResponse('''
    <h1>Página Interna</h1>
    <p>Esta é uma página interna do sistema institucional.</p>
    <a href="/">Voltar para a página inicial</a>
    ''')

def sobre(request):
    return HttpResponse('''
    <h1>Sobre o Sistema Institucional</h1>
    
    <p>Este sistema foi criado como um projeto academico.</p>
    
    <p>Equipe:</p>
    <ul>
        <li>Davi Vinícius dos Santos Mello</li>
    </ul>
    
    <a href="/">Voltar para a página inicial</a>
    ''')

def projetos(request):
    return HttpResponse('''
    <h1>Projetos do Sistema Institucional</h1>
    
    <ul>
        <li>Sistema de Biblioteca - Controle de Livros</li>
        <li>Sistema de Eventos - Organização academ9ica</li>
        <li>Sistema Escolar - Controle de lunos</li>
    </ul>
    
    <a href="/">Voltar para a página inicial</a>
    ''')
def contato(request):
    return HttpResponse('''
    <h1>Contato</h1>
    
    <p>Email: contato@sistema-institucional.com</p>
    <p>Telefone: (11) 1234-5678</p>
    <p>Endereço: Rua Exemplo, 123 - Cidade, País</p>

    <p>Desenvolvedores</p>
    <ul>
        <li>Davi Vinícius dos Santos Mello</li>    
    </ul>
                        
    <a href="/">Voltar para a página inicial</a>
    ''')