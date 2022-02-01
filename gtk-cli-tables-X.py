#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf, Gdk, GLib
import random
from PIL import Image, ImageDraw

class xGtk(Gtk.Window):

    def __init__(self):
        self.score = 0
        self.tour = 0
        self.facteur1  = (1, 10)
        self.facteur2 = (1, 10)
        self.list = []
        self.tablesNiveau = 0

        # Creation fenetre
        Gtk.Window.__init__(self, title="Tables de multiplication")
        self.set_default_size(500, 500)
        self.set_border_width(10)
        self.set_resizable(True)
        #self.set_icon_from_file("apropos.png")
        self.set_border_width(10)

        # Pour la capture de la touche <ENTRER>
        self.connect("key-press-event",self.on_key_press_event)

        # Creation GRIB
        self.grid = Gtk.Grid()
        self.grid.set_column_homogeneous(False)
        self.grid.set_row_homogeneous(False)
        self.grid.set_column_spacing(6)
        self.grid.set_row_spacing(6)

        # Image
        self.creer_image(8,8)

        self.image = "image.png"
        pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(filename=self.image, width=150, height=150,
                                                         preserve_aspect_ratio=False)
        self.image = Gtk.Image.new_from_pixbuf(pixbuf)


        # Label multiplication
        self.lblProduit = Gtk.Label(label='Facteur 1 X Facteur 2')

        # Entry resultat
        self.entryResultat = Gtk.Entry()
        self.entryResultat.set_text("Résultat")

        # Button suivant
        self.btnSuivant = Gtk.Button("Suivant")

        # Button Commencer Jeux
        self.btnCommencer = Gtk.Button("GO")

        # Label Score
        self.labelScore = Gtk.Label(label="Score")


        # Btn Tables
        self.btnTables = [0,1,2,3,4,5,6,7,8,9]
        self.button_chiffres = [0] * 9

        for i in range(1,10):
            self.btnTables[i] = Gtk.Button(label=i)
            self.btnTables[i].connect('clicked', self.select_tables)

        # Attache sur le GRID ACCUEIL
        self.grid.attach(self.btnTables[1],0,0,1,1 )
        self.grid.attach(self.btnTables[2],1,0,1,1 )
        self.grid.attach(self.btnTables[3],2,0,1,1 )

        self.grid.attach(self.btnTables[4],0,1,1,1 )
        self.grid.attach(self.btnTables[5],1,1,1,1 )
        self.grid.attach(self.btnTables[6],2,1,1,1 )

        self.grid.attach(self.btnTables[7],0,2,1,1 )
        self.grid.attach(self.btnTables[8],1,2,1,1 )
        self.grid.attach(self.btnTables[9],2,2,1,1 )

        self.btnToutesTables = Gtk.Button(label="Toutes les tables")
        self.btnToutesTables.connect('clicked', self.select_tables)
        self.grid.attach(self.btnToutesTables,0,3,3,1)



        self.grid.attach(self.btnCommencer,0,4,1,1)



        # Attache sur le GRID JEU
        self.grid.attach(self.image,0,0,1,1)
        self.grid.attach(self.lblProduit,1,0,1,1)
        self.grid.attach(self.entryResultat,0,1,1,1)
        self.grid.attach(self.btnSuivant,1,1,1,1)
        self.grid.attach(self.labelScore, 0,3,1,2)

        # Les callabcks
        self.btnCommencer.connect("clicked",self.commencer_jeux)
        self.btnSuivant.connect("clicked", self.suivant)

        self.add(self.grid)
        self.show_all()
        self.widgets_accueil('show')


    def select_tables(self, btn):
        if str(btn.get_label()) in '123456789':
            self.facteur2 = (int(btn.get_label()), int(btn.get_label()))
        self.commencer_jeux(btn)

    def on_timeout(self, user_data):
        self.new_value = self.progressbar.get_fraction() + 0.01
        if self.new_value > 1:
            self.entryResultat.set_text('999999')
            self.suivant(self)
            self.new_value = 0
        self.progressbar.set_fraction(self.new_value)
        #print(self.new_value)
        return True


    def widgets_accueil (self, state):
        if state == 'show':
            self.image.hide()
            self.lblProduit.hide()
            self.entryResultat.hide()
            self.btnCommencer.show()
            self.labelScore.hide()
            self.btnSuivant.hide()
            #self.progressbar.hide()
        else:
            self.image.show()
            self.lblProduit.show()
            self.entryResultat.show()
            self.labelScore.show()
            self.btnSuivant.show()
            #self.progressbar.show()
            self.btnCommencer.hide()
            for i in range(1,10):
                self.btnTables[i].hide()
            self.btnToutesTables.hide()

    def on_key_press_event(self, widget, event):
        # DEBUG
        print("Key press on widget: ", widget)
        print("          Modifiers: ", event.state)
        print("      Key val, name: ", event.keyval, Gdk.keyval_name(event.keyval))

        # Si <ENTER> <RETURN> on simule le button SUIVANT
        if Gdk.keyval_name(event.keyval) == "Return":
            self.suivant(self)

    def suivant(self, btn):

        if self.tour < 10:


            self.resultat = int(self.list[self.tour][0]) * int(self.list[self.tour][1])
            print(self.resultat)

            if self.resultat == int(self.entryResultat.get_text()):
                self.score += 1
            else:
                pass

            # Réinitialise la progressbar
            self.progressbar.set_fraction(0)

            self.tour += 1
            print(self.score , " sur " , self.tour)

            self.labelScore.set_text('Score : ' + str(self.score) +  ' sur ' + str(self.tour))
            self.entryResultat.set_text("")
            self.update_image(self.list[self.tour][0], self.list[self.tour][1])
            self.update_label()
            self.entryResultat.grab_focus()



        else:
            print("partie finie")
            exit()



    def update_label(self):
        label = str(self.list[self.tour][0]) + " X " + str(self.list[self.tour][1]) + " ="
        print(label)
        self.lblProduit.set_text(label)


    def commencer_jeux(self, btn):
        self.widgets_accueil("hide")

        # Création d'une série de 10 X
        for i in range(10):
            first = (random.randint(self.facteur1[0], self.facteur1[1]))
            second = (random.randint(self.facteur2[0], self.facteur2[1]))
            self.list.extend([(first,second)])
            #message = "{} X {} = ".format(first, second)

        # DEBUG
        for i_line, line in enumerate(self.list):
            print(i_line, ' : ', line)

        # Nouvelle image
        self.update_label()
        self.update_image(self.list[self.tour][0], self.list[self.tour][1])

        # Initialisation de la zone de saisie
        self.entryResultat.set_text('')
        self.entryResultat.grab_focus()

        # Pour le Timer
        self.Timeout = 50
        self.timeout_id = GLib.timeout_add(self.Timeout, self.on_timeout, None)

        # ------ Progress Barr
        self.progressbar = Gtk.ProgressBar()
        self.grid.attach(self.progressbar, 0, 2, 2, 1)
        self.progressbar.show()

        # ------ Start
        self.progressbar.set_fraction(0)



    def creer_image(self, f1, f2)  :
        x = 5
        y = 5
        # Fond transparent
        #img = Image.new('RGBA', (120, 120), (255, 0, 0,0))
        img = Image.new('RGBA', (120, 120), (255, 0, 0))

        xbase = x
        l = 10
        draw = ImageDraw.Draw(img)
        # Dessin du manche
        for i in range(f1):
            if (i % 2) == 0:
                backcolor = "yellow"
                pencolor = "black"
            else:
                backcolor = "red"
                pencolor = "black"
            for i in range(f2):
                draw.rectangle([(x, y), (x + l, y + l)], fill=backcolor, outline=pencolor)
                x = x + l
            x = xbase
            y = y + l
        img.save('image.png')



    def update_image(self, f1, f2)  :
        self.creer_image(f1,f2)

        pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(filename="image.png", width=200, height=200,
                                                         preserve_aspect_ratio=False)
        self.image.set_from_pixbuf(pixbuf)

def main():
    """
    La boucle de lancement
    :return:
    """
    win = xGtk()
    win.move(50,50)
    win.connect("destroy", Gtk.main_quit)
    Gtk.main()

"""
 Boucle main()
"""
if __name__ == "__main__":
    # execute only if run as a script
    main()
