#PERMITIR EDITAR NOTAS, MEDIANTE CLICKS Y SELECCIONES,
# CALCULAR NOTAS CLICKEADAS A PARTIR DEL TIEMPO Y LA POSICION DE LAS TECLAS DEL PIANO
from direct.gui.DirectGui import DirectScrollBar



#AGREGAR PARA MOVER TODAS EN BASE A C4 MAL MAPEADO, ALGO COMO TRASPOSE
#LOS SONIDOS TIENEN LIMITE, SI SE PASA ESE LIMITE ES INNECESARIO  SEGUIR TOCANDO ESA NOTA
class Edicion:
    def __init__(self):
        #OBTENER CANCION ACTUAL AL CLICKEAR ICONO
        #AL OBTENER FOCUS ENVIAR UNA PAUSA AL JUEGO
        #REANUDAR SI SE PIRDE EL FOCO
        #GUARDAR COPIA DE ARCHIVO ACTUAL
        
        self.copia_actual = None
        # self.scroll = DirectScrollBar(range= (0, 1),orientation="vertical" )        
        # self.scroll.setPos(1,0,0)
        

    #TALVEZ CAMBIAR ESTO A UNA FUNCION QUE APLIQUE LA ACCION REQUERIDA
    def reemplazar_todas_las_ocurrencias(self, nota_a_cambiar, nueva):
        #RECIBE nota_a_cambiar "C4" Y BUSCA TODAS LAS OCURRENCIAS,
        #REEMPLAZAR LOS VALORES POR nueva
        pass

    def reemplazar_nota(self):
        pass

    def borrar_nota(self):
        pass

    def borrar_todas_las_ocurrencias(self):
        pass

    def comprobar_colision(self):
        pass


        