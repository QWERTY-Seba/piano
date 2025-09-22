from direct.gui.DirectGui import DirectFrame, DirectRadioButton, DirectButton, DirectCheckButton, DirectEntry, DirectOptionMenu





class Menu(DirectFrame):
    def __init__(self, app):
        DirectFrame.__init__(self, frameColor=(1, 1, 1, 1),
                      frameSize=(-3, 3, 0.8, 1),
                      pos=(0,0,0))
        self.initialiseoptions(Menu)

        self.subframes = {}
        self.botones = []

        #TALVEZ CADA UNA DE ESTAS DEBERIA REPRESENTAR UNA CLASE
        self.categorias = ["Archivo"
        ,"Reproduccion" 
        ,"Edicion" #EDITAR LA CANCION ACTUAL
        ,"Sonido" #TALVEZ ESTO SEA CONFIGURACION O NO
        ,"Configuracion"  
        ,"Preferencias"
        ,"Personalizacion"
        ,"Practica" 
        ,"Multiplayer"]
        


        
        for i, nombre in enumerate(self.categorias):
            boton = DirectRadioButton(
                text=nombre,
                variable=[],
                value=[nombre],
                scale=0.035,
                pos=(-1 + 0.3 * i, 0, 0.95),
                boxPlacement= "center",
                parent=self,
                command=self.mostrar_categoria,
                extraArgs=[nombre]
            )
            
            boton.indicator.hide()
            boton.setOthers(self.botones)
            self.botones.append(boton)

            subframe = DirectFrame(frameColor=(0,0 , 1, 0.25),
                      frameSize=(-3, 3, 0.8, 0.93),
                      pos=(0,0,0))
            subframe.hide()
            self.subframes[nombre] = subframe

        DirectButton(text="Escoger archivo",scale=0.05,pos=(-1, 0, 0.8),    command= app.abrir_selector_archivo, parent=self.subframes["Archivo"])

        DirectButton(text="Pausar",scale=0.05,pos=(-1, 0,  0.8), command=app.pausar, parent=self.subframes["Reproduccion"])
        DirectButton(text="Reanudar",scale=0.05,pos=(-0.7, 0,  0.8),    command=app.reanudar, parent=self.subframes["Reproduccion"])
        DirectButton(text="Reinicar",scale=0.05,pos=(-0.6, 0,  0.8),    command=app.reiniciar, parent=self.subframes["Reproduccion"])
        DirectCheckButton(text="Esperar pulsacion de teclas",scale=0.05,pos=(-0.3, 0, 0.8),    command=app.cambiar_MODO_ESPERAR_PULSACION_TECLAS, parent=self.subframes["Reproduccion"])
        DirectEntry(scale=0.05, pos=(0,0, 0.8),initialText="Saltar a", numLines=1,command=app.cambiar_tiempo,  parent=self.subframes["Reproduccion"])
        DirectEntry(scale=0.05, pos=(0.3,0, 0.8),initialText="BPM", numLines=1,command=app.cambiar_bpm, parent=self.subframes["Reproduccion"])

    def mostrar_categoria(self, nombre):
        for key, frame in self.subframes.items():
            if key == nombre:
                frame.show()
            else:
                frame.hide()

    #GUARDAR CONFIG PARA QUE NO HAYA QUE REHACERLA
    def guardar_config():
        pass

    def cargar_config():
        pass

    #PERMITIR MOVER Y RECOLOCAR CUALQUIER BOTON
    def drag_and_drop():
        pass
    
    #ORGANIZAR LOS BOTONES PARA QUE OCUPEN UN ESPACIO FIJO Y NO SE SOBREPONGAN
    def calcular_flujo_botones():
        pass

    #EN CASO DE FALTAR ESPACIO, AGRUPAR
    def crear_grupo_botones():
        pass
