# El arch del examen se tenía que llamar practica32.py
from abc import abstractmethod, ABC

class Empleado(ABC):
    def __init__ (self, id_empleado : int, nombre : str, salario_base : float = 0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self):
        pass
    
    @abstractmethod
    def obtener_rol(self):
        pass

    def __str__(self):
        return f"[{self.id_empleado}] {self.nombre} | Rol = {self.obtener_rol()} | Salario = {self.calcular_salario()}"
        

    def __gt__(self, other):
        return self.calcular_salario() > other.calcular_salario()
        # > compara ambos salarios y devuelve True o False
    
    ''' Según la profe(?
    def __gt__(self, empleado):
        es_superior = False
        if self.calcular_salario() > empleado.calcular_salario():
            es_superior = True
        return es_superior
    '''

    
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado : int, nombre : str, salario_base : float = 0, bono_fijo : float = 100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo

    def calcular_salario(self):
        return self.salario_base + self.bono_fijo

    def obtener_rol(self):
        return f"Tiempo Completo"

class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado : int, nombre : str, horas : int, salario_hora : float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self):
        return self.horas * self.salario_hora

    def obtener_rol(self):
        return f"Tiempo Parcial"

class Gerente(Empleado):
    def __init__(self, id_empleado : int, nombre : str, salario_base : float = 0, empleados_a_cargo : int = 0, comision_por_empleado : float = 0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self):
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self):
        return f"Gerente"


etc = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)
etp = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)
g = Gerente(3, "Bulbasaur", 1500, 10, 50)
print(etc.calcular_salario())
print(etp.calcular_salario())
print(g.calcular_salario())

print(etc)
print(etp)
print(g)

print(g > etc)  # True
print(etc > etp) # True
print(etp > g)   # False
    


        