import json
import random
import winsound
from tkinter import Tk, filedialog

import keyboard
from direct.gui.DirectGui import *
from direct.gui.DirectGui import DirectButton, DirectEntry, DirectFrame
from direct.showbase.ShowBase import ShowBase
from panda3d.core import (CardMaker, ClockObject, LineSegs, NodePath, TextNode,
                          TransparencyAttrib, Vec3, Vec4)

from menu import Menu
from teclado import Teclado
from edicion import Edicion
#0 blanca 1 negra
botones = {
    "Archivo" : [{ "tipo" : "DirectButton", "text" : "Escoger archivo","command":  "self.abrir_selector_archivo"}]    
    ,"Reproduccion" : []
    ,"Edicion"  : [] #AGREGAR COLISION A TODOS LAS NOTAS DENTRO DE UN RANGO DE 2 SEGUNDOS A PARTIR DE UNA POOL, CUANDO SE MUEVA AGREGAR O QUITAR
    ,"Sonido"  : []
    ,"Configuracion" : []  
    ,"Preferencias" : []
    ,"Personalizacion" : []
}




#TALVEZ LA CLASE ARCHIVO DEBA MANTENER LOS VALORES DEL ARCHIVO ACTUAL PARA QUE LAS DEMAS CLASES PUEDAN USARLO
class FallingRects(ShowBase):
    def __init__(self):
        super().__init__()
        
        
        
        # self.camLens.setFilmSize(2560, 1080)
        # self.camLens.setFov(75)
        # self.camLens.setAspectRatio(2560 / 1080)

        self.y_teclado = -0.65
        self.modo_render = self.render2d#self.aspect2d #
        self.ultimo_tiempo = 0
        self.puntero = 0
        self.MODO_ESPERAR_PULSACION_TECLAS = False
        self.esperando_pulsacion_teclas = False
        self.saltar_a = None
        #CAMBIAR A UN SISTEMA DE CREACION DE BOTONES
        #SI SE DESACTIVA, QUITAR CUALQUIER COLOR QUE SE HAYA AGREGADO A LAS  TECLAS
        
        DirectCheckButton(text="Dibujar division de octavas",scale=0.05,pos=(0.85, 0, 0.3),    command=self.cambiar_MODO_ESPERAR_PULSACION_TECLAS)
        OnscreenText(text="TECLAS A PRESIONAR", pos=(0.85,0.2), scale=0.05)
        self.ui_teclas_a_presionar  = OnscreenText(text="_", pos=(0.85, 0.1), scale=0.05, mayChange=1)
        self.texto_cronometro = OnscreenText(text="0", pos=(0.85, 0), scale=0.05, mayChange=1)
        self.texto_cronometro_musical = OnscreenText(text="0", pos=(0.85, -0.1), scale=0.05, mayChange=1)
        
        

        #AGREGAR DIFERENTES MODOS DE DIBUJO, O QUE SE CONFIGURABLE Y LUEGO ALTERNABLE
        # DirectButton(text="Alternar texto en teclas",scale=0.05,pos=(0.85, 0, -0.3),command=self.alternar_texto_teclas)

        # #ESTA FUNCION DEBERIA SER CONFIGURABLE TALVEZ
        # DirectCheckButton(text="Destacas Notas separadas, tocadas juntas",scale=0.05,pos=(0.85, 0, -0.4),    command=self.cambiar_MODO_ESPERAR_PULSACION_TECLAS)
        # DirectCheckButton(text="Destacar arpergios",scale=0.05,pos=(0.85, 0, -0.5),    command=self.cambiar_MODO_ESPERAR_PULSACION_TECLAS)
        # DirectButton(text="Modo partitura + piano",scale=0.05,pos=(0.85, 0, -0.6),    command=self.cambiar_MODO_ESPERAR_PULSACION_TECLAS)
        # DirectCheckButton(text="Mostrar Fingering",scale=0.05,pos=(0.85, 0, -0.7),    command=self.cambiar_MODO_ESPERAR_PULSACION_TECLAS)
        # DirectEntry(scale=0.05, pos=(0.85,0, -0.8),initialText="Transformar video yt", numLines=1,command=self.cambiar_tiempo)
        # DirectEntry(scale=0.05, pos=(0.85,0, -0.9),initialText="Crear Division a repetir", numLines=1,command=self.cambiar_tiempo)
        

        #CALCULAR PARA QUE LAS TECLAS SIEMPRE TARDEN 1 SEGUNDO EN LLEGAR AL TECLADO
        #HAY QUE MAPPEAR LA VELOCIDAD CON EL TAMAÑO DE LAS TECLAS
        #ALGUNOS DE ESTOS DEBERIAN COMPARTIRSE ENTRE TECLADO Y JUEGO; TALVEZ SEA CONFIG
        self.cantidad_teclas = 88
        self.cantidad_blancas = 52
        self.ancho_blancas = 2 / (self.cantidad_blancas ) 
        self.cantidad_negras = 36
        self.ANCHO_BLANCA = self.ancho_blancas * 0.9
        self.ANCHO_NEGRA = self.ancho_blancas * 0.5
        self.OFFSET_NEGRA = self.ancho_blancas * 0.75
        self.posicion_inicial_teclas = 1

        #CAMBIAR A BOUNDS O DIMENSIONES DE TECLAS; ESTO CALCULA LA ALTURA
        self.ALTURA_NEGRAS = self.y_teclado + (-1 - self.y_teclado) * 0.65
        self.letras_ = {
            "sharp_solo_letra" : [],
            "sharp_letra_digito" :[], 
            "blanca_solo_letra" : [],
            "blanca_letra_digito" : []
        }




        
        
        self.movimiento_base = 100#bpm
        self.bpm = 100
        self.segundos_por_beat = 60 / self.movimiento_base #self.bpm 
        self.factor = self.bpm / self.movimiento_base
        self.tiempo_pausado = None
        self.velocidad_teclas = 0.5 * self.factor
        
        self.rectangles = []
        self.cargar_notas(r"G:\ExtensionChrome\synthesia\sebaba.json")
        #self.cargar_notas(r"G:\ExtensionChrome\synthesia\video_tipo2.json")
       # self.crear_notas(self.json_data2["notes"].items(), es_midi_de_usuario=True)
        
        #PARA EVITAR MODIFICAR EL REAL TIME DEL GLOBAL OBJECT
        self.reloj_musical = ClockObject()


        # #DIBUJAR TODOS LOS GUI QUE SEAN ALTERNABLES
        # self.dibujar_separacion_octavas()
        # self.dibujar_texto_teclas(0) #PASAR EL MODO DEFAULT, PARA SABER QUE DEJAR Y QUE NO



        self.taskMgr.add(self.update_rectangles, "updateRects")
        ClockObject.getGlobalClock().reset()
        ClockObject.getGlobalClock().setMode(ClockObject.MLimited)
        ClockObject.getGlobalClock().setFrameRate(60)

        #self.taskMgr.doMethodLater(1, self.reproducir_sonido, "ReproducirSonidoTask")
    def reiniciar(self):
        self.cambiar_tiempo(0)
        self.reanudar()





    
        



    def cambiar_MODO_ESPERAR_PULSACION_TECLAS(self, n):
        self.MODO_ESPERAR_PULSACION_TECLAS = not self.MODO_ESPERAR_PULSACION_TECLAS

    def cambiar_tiempo(self, n):
        #USAR EL RELOJ MUSICAL Y CAMBIAR A
        #VALIDAR QUE EL VALOR ESTE DENTRO DE LOS PARAMETROS
        print(f"saltando a {n}")
        self.saltar_a = float(n) 

    def cambiar_bpm(self, n):
        self.bpm = int(n) 
        self.factor = self.bpm / self.movimiento_base
        self.velocidad_teclas = 0.5 * self.factor
    
    def pausar(self):
        self.tiempo_pausado = self.reloj_musical.getRealTime()
        self.velocidad_teclas = 0
    
    def reanudar(self):
        self.velocidad_teclas = 0.5 * self.factor

    def abrir_selector_archivo(self):
        # Ocultar la ventana principal de Tkinter


        archivo = filedialog.askopenfilename(
            title="Seleccionar archivo MIDI",
            filetypes=(("Archivos MIDI", "*.mid *.midi"), ("Todos los archivos", "*.*"))
        )

        if archivo:
            print(f"Archivo seleccionado: {archivo}")
            self.json_data = json.loads(self.data)
            self.taskMgr.remove("updateRects")  # Detiene la tarea
            self.crear_notas(self.json_data["notes"].items())
            self.taskMgr.add(self.update_rectangles, "updateRects")

            #self.reanudar()


            

    def reproducir_sonido(self, task):
        winsound.PlaySound(r"C:\Users\Seba\Music\midi_test.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        return task.done  # Finaliza la tarea



    def activar_tecla(self, sonido, tecla, i):
        print(sonido, tecla)
        winsound.Beep(frequency=1000*(i+1),duration=5)
        pass
    

#TALVEZ MOVER EL TECLADO A UNA CLASE PERSONAL PARA MANEJAR LAS INTERACCIONES DE LAS TECLAS Y POSICIONES
    def cargar_notas(self, path):
        #A PARTIR DE UN JSON CREAR EL ARCHIVO DE ESPERA DE NOTAS r"G:\ExtensionChrome\synthesia\video.json"
        self.data = open(path, "r").read()
        self.json_data = json.loads(self.data)

        ultimo_tiempo = -1
        idx = -1
        res = []
        for nota in self.json_data["notes"]:
            #ultimo tiempo talvez no es necesario, pero sirve para evitar index error
            if nota["start"] == ultimo_tiempo:
                res[idx][1].append(nota["name"])
            else:
                res.append([nota["start"], [nota["name"]]])
                ultimo_tiempo = nota["start"]
                idx += 1

        self.tiempos_notas = res
        self.crear_notas(self.json_data["notes"])
        

    #CREAR MODO QUE RECIBE UN MIDI Y LO DIBUJA
    #DETECTAR NOTA MAXIMA Y MINIMA
    def crear_notas(self, midi, es_midi_de_usuario = False):
        for rect in self.rectangles:
            rect.removeNode()
        self.rectangles.clear()

        k = ["A","B","C","D","E","F","G"]
        es_midi_de_usuario = int(es_midi_de_usuario)

        for key in midi:    
        #for nota, duraciones in midi:
        #    for key in duraciones:
            nota = key["name"]    
            letra = nota[0]
            sharp = False
            octava = 0
            kidx = k.index(letra)
            
            grosor = self.ANCHO_BLANCA
            if "#" in nota:
                grosor = self.ANCHO_NEGRA
                sharp = True
                octava = int(nota[2:])
            else:
                octava = int(nota[1:])

            
            #TALVEZ AGREGAR FUNCION QUE TRANSFORME Y VALIDE
            color = key.get("color")
            #PANDA USA RGB, cv2 USA BGR
            if color is None:
                color  = (es_midi_de_usuario,grosor*10, 0, 1-(0.5* es_midi_de_usuario))
            else:
                color = (color[2] / 255, color[1] / 255, color[0] / 255 , 1-(0.5* es_midi_de_usuario) )

            largo = (key["end"] - key["start"])*0.5
            cm = CardMaker("rectangle")
            cm.setColor(*color)
            cm.setFrame(grosor, 0, largo, 0)  # Tamaño del rectángulo
            
            
            #TALVEZ AJUSTAR A LA ESCALA DE RESOLUCION O AL ASPECT RATIO
            rect = NodePath(cm.generate())
            rect.setPythonTag("tiempo_inicial", key["start"])
            rect.setPythonTag("tiempo_fin", key["end"])
            rect.setTransparency(TransparencyAttrib.M_alpha)
            rect.setBin("background",  es_midi_de_usuario)
            rect.reparentTo(self.modo_render)  # Usar render2d para escena 2D
        
            text_node = TextNode(f"text_{nota}")
            text_node.setText(nota)  # Mostrar la nota musical en el rectángulo
            text_node.setAlign(TextNode.ACenter)  # Centrar el texto
            
            text_np = rect.attachNewNode(text_node)  # Adjuntar al nodo rect
            text_np.setPos(0.01,0,0)
            text_np.setScale(0.02,0.01,0.04)
            

            #SOLODEBUG
            text_node2 = TextNode(f"duracion_{key['start']}")
            text_node2.setText(str(key['start']))  # Mostrar la nota musical en el rectángulo
            text_node2.setAlign(TextNode.ACenter)  # Centrar el texto
            
            text_np2 = rect.attachNewNode(text_node2)  # Adjuntar al nodo rect
            text_np2.setPos(0.01, 0, 0.1)
            
            text_np2.setScale(0.02,0.01,0.04)


            #POS -1 > 1 izquierda derecha, abajo arriba
            
            
            #C1 = 4
            #C1 ES LA MAS BAJA, SI LA TECLA ESTA FUERA DE RANGO TALVEZ TOCARLA AUTOMATICAMENTE O  HACER ALGO
            #CAMBIAR A ALGO DINAMICO; NO TODOS LOS TECLADOS TIENEN EL MISMO TAMAÑO
            #CAMBIAR A ALGO QUE TENGA MAS SENTIDO

            indice_tecla = (octava  -1   ) * 7 
            indice_tecla += kidx   
            x_pos = -1 + (self.ancho_blancas * indice_tecla)

            if sharp:
                x_pos += self.OFFSET_NEGRA
            

            #CAMBIAR A ALGO MAS EFICIENTE, SE ESTAN CREANDO Y MOVIENDO TODAS LAS TECLAS A LA VEZ
            #PARA NO DIVIDIR POR CERO
            if key["start"] == 0:
                y_pos = self.posicion_inicial_teclas
            else:
                y_pos = self.posicion_inicial_teclas + (key["start"] * 0.5  )
                
            rect.setPos(x_pos, 0, y_pos)
            
            self.rectangles.append(rect)
    
    

    #LA FUNCION DE AVANZAR O RETROCEDER DEBERIA RECALCULAR LAS POSICIONES DE LAS NOTAS
    def update_rectangles(self, task):
        
        #CAMBIAR RELOJ A ATRIBUTO DE CLASE
        #AGREGAR COMPATIBILIDAD PARA QUE NO SEA OBLIGATORIO
        reloj = ClockObject.getGlobalClock()
        
        cronometro = self.reloj_musical.getRealTime() * self.factor
        self.texto_cronometro.setText(str(round(cronometro,2))) 

        if self.MODO_ESPERAR_PULSACION_TECLAS and self.puntero < len(self.tiempos_notas): 
            #EL MARGEN ES NECESARIO EN CASO DE QUE UN FRAME COINCIDA Y SE SALTE LA COMPARACION
            MARGEN_ERROR_TIMING_NOTAS = 0.1
            diferencia_nota = abs(cronometro - self.tiempos_notas[self.puntero][0])
            
            if self.esperando_pulsacion_teclas or diferencia_nota <= MARGEN_ERROR_TIMING_NOTAS:
                #ESPERAR PULSACION DE TECLA
                #SOLAMENTE INTERRUMPIR EL MOVIMIENTO DE NOTAS, EL RESTO DEBERIA SEGUIR FUNCIONANDO
                
                
                ########################
                #TEST AQUI, CAMBIAR
                red = [letra[0] for letra in self.tiempos_notas[self.puntero][1]]
                teclas_esperar = "+".join(red)
                

                #REVISAR QUE EL PROGRAMA NO SE CONGELE AL ESPERAR
                if not keyboard.is_pressed(teclas_esperar):
                    if not self.esperando_pulsacion_teclas:
                        #TALVEZ AGREGAR FUNCION PARA CAMBIAR EL TEXTO CUANDO RECIEN SE TERMINE
                        #AGREGAR COLORES A LAS TECLAS
                        # for tecla in self.tiempos_notas[self.puntero][1]:
                        #     self.teclas[tecla].setColor(1,0.7,0,1)

                        debugtext = " ".join(self.tiempos_notas[self.puntero][1])
                        self.ui_teclas_a_presionar.setText(debugtext)
                    self.esperando_pulsacion_teclas = True

                    return task.cont
                
                # for tecla in self.tiempos_notas[self.puntero][1]:
                #     if "#" in tecla:
                #         self.teclas[tecla].setColor(0,0,0,1)    
                #     else:
                #         self.teclas[tecla].setColor(1,1,1,1)

                self.ui_teclas_a_presionar.setText("_")
                
                self.reloj_musical.setRealTime(self.tiempos_notas[self.puntero][0])
                self.esperando_pulsacion_teclas = False
                self.puntero += 1

        dt = reloj.getDt()
   
        for rect in self.rectangles:
            x, y, z = rect.getPos()
            
            #ALTERNATIVAMENTE SE PODRIA CAMBIAR A UN CALCULO DE LA POSICION EN BASE AL RELOJ INTERNO, 
            if self.saltar_a is not None:
                #CAMBIAR EL CALCULAR POS A UNA FUNCION PARA EVITAR CAMBIAR VARIAS PARTES
                #TALVEZ CAMBIAR A 0 SIENDO CUANDO 0 LLEGA A Y TECLADO
                nueva_posicion = self.posicion_inicial_teclas + ( rect.getPythonTag("tiempo_inicial")  - self.saltar_a ) * 0.5
                print(nueva_posicion, rect.getPythonTag("tiempo_inicial") )
                rect.setZ( nueva_posicion) 
            else:
                rect.setPos(rect.getPos() + Vec3(0,0,-self.velocidad_teclas * dt))  # Reducir Y gradualmente
            
            end = rect.getPythonTag("tiempo_fin")
            #CAMBIAR A BASADO EN TIEMPO
            if end <= 0:  # Reiniciar cuando llega al fondo
                rect.hide()
            if end > 0:
                rect.show()
        
        if self.saltar_a is not None:
           self.saltar_a = None 
        return task.cont

if __name__ == "__main__":
    app = FallingRects()
    menu = Menu(app)
    teclado = Teclado(app)
    edicion = Edicion()
    app.run()
