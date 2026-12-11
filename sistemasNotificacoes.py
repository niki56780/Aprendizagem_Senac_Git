#Exercício 10 – Sistema de Notificações
#Crie uma classe abstrata Notificacao.
#Requisitos:
#Crie um método abstrato enviar().
#Crie uma classe NotificacaoEmail.
#Crie uma classe NotificacaoSMS.
#Crie uma classe NotificacaoPush.
##Cada classe deverá implementar sua própria forma de envio, façam um mock
#disso com uma mensagem diferente no return.


from abc import ABC, abstractmethod

class Notificacao(ABC):

    @abstractmethod
    def enviar(self):
        pass


class NotificacaoEmail(Notificacao):

    def enviar(self):
        return "E-mail enviado com sucesso!"


class NotificacaoSMS(Notificacao):

    def enviar(self):
        return "SMS enviado com sucesso!"


class NotificacaoPush(Notificacao):

    def enviar(self):
        return "Notificação Push enviada com sucesso!"


# Criação dos objetos
email = NotificacaoEmail()
sms = NotificacaoSMS()
push = NotificacaoPush()


# Simulação dos envios
print(email.enviar())
print(sms.enviar())
print(push.enviar())
