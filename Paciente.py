class Paciente:
    def __init__(self,nome,cpf,sintomas):
        self.__nome = nome
        self.__cpf = cpf
        self.__sintomas =  sintomas
       

    def __str__(self):
        return f"nome:{self.__nome}, cpf:{self.__cpf}, sistomas:{self.__sintomas}"
    
    #metodos getters
    @property
    def nome(self):
        return self.__nome
    
    @property
    def cpf(self):
        return self.__cpf
    
    @property
    def sintomas(self):
        return self.__sintomas
    
    #metodos setters
    @nome.setter
    def nome(self,novo_nome):
        if len(novo_nome) > 0 and isinstance(novo_nome,str):
            self.__nome = novo_nome
        else:
            return "Erro:Digite um nome valido"
    
    @cpf.setter
    def cpf(self,novo_cpf):
        if len(novo_cpf) == 11 and isinstance(novo_cpf,str):
            self.__cpf = novo_cpf
        else:
            return "Erro:Digite um cpf valido"

    @sintomas.setter
    def sintomas(self,novo_sintoma):
        if len(novo_sintoma) > 0 and isinstance(novo_sintoma,str):
            self.__sintomas = novo_sintoma
        else:
            return "Erro:Digite um sintoma valido"


   

