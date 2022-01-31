#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf, Gdk, Pango
import random
from PIL import Image, ImageDraw


class xGtk(Gtk.Window):


    def __init__(self):
        self.score = 0
        self.tour = 0
        self.facteur1  = (1, 10)
        self.facteur2 = (1, 10)
        self.list = []

        # Creation fenetre
        Gtk.Window.__init__(self, title="Tables de multiplication")
        self.set_default_size(500, 500)
        self.set_border_width(10)
        self.set_resizable(True)
        #self.set_icon_from_file("apropos.png")
        self.set_border_width(10)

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


        # Attache sur le GRID
        self.grid.attach(self.image,0,0,1,1)
        self.grid.attach(self.lblProduit,1,0,1,1)
        self.grid.attach(self.entryResultat,0,1,1,1)
        self.grid.attach(self.btnSuivant,1,1,1,1)
        self.grid.attach(self.btnCommencer,0,2,1,1)

        # Les callabcks
        self.btnCommencer.connect("clicked",self.commencer_jeux)
        self.btnSuivant.connect("clicked", self.suivant)

        self.add(self.grid)

        self.show_all()




    def suivant(self, btn):

        if self.tour < 10:

            self.resultat = int(self.list[self.tour][0]) * int(self.list[self.tour][1])
            print(self.resultat)

            if self.resultat == int(self.entryResultat.get_text()):
                self.score += 1
            else:
                pass
            print(self.score , " sur " , self.tour + 1)

            self.tour += 1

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


    def creer_image(self, f1, f2)  :
        x = 5
        y = 5
        img = Image.new('RGBA', (120, 120), (255, 0, 0, 0))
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
