import re

class Data:
    def __init__(self,data,horario):
        self.data = data
        self.horario = horario
        self.lista_datas_horarios = []

    def __str__(self):
        return f"data:{self.data}, horario:{self.horario}"
    
    #metodos getters
    @property
    def data(self):
        return self.__data
    
    @property
    def horario(self):
        return self.__horario
    
    #metodos setters
    @data.setter
    def data(self,nova_data):
     padrao_data = r"\d{2}/\d{2}/\d{4}"

     if re.fullmatch(padrao_data,nova_data):
         self.__data = nova_data
     else:
        raise ValueError("Erro:digite uma data valida")

    @horario.setter
    def horario(self,novo_horario):
        padrao_horario = r"([01][0-9]|2[0-3]):[0-5][0-9]"

        if re.fullmatch(padrao_horario,novo_horario):
            self.__horario = novo_horario
        else:
            raise ValueError("Erro:Digite um horario valido")



        

