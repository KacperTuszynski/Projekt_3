import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5.uic import loadUi
import requests
from datetime import datetime
from random import randint
from numpy import random as numpy_random
import pandas as pd
import scipy

# pip install requests PyQt5 numpy pandas scipy (pobieranie i instalacja wszystkich bibliotek)


class AnalizaLotto():

    def __init__(self,url):
        self.url=url
        self.lotto_data={}
        self.lotto_seria={}

    def load_lotto_data(self):
        response=requests.get(self.url)
        lines=response.text.strip().splitlines()

        for line in lines:
            parts=line.split(' ')
            draw_number=parts[0]
            draw_date=parts[1]
            draw_numbers=parts[2].split(',')

            #lotto.data przechowuje klucz - data i odpowiadające im wartość - losowania 
            self.lotto_data[draw_date]=draw_numbers
            #lotto.seria przechowuje klucz - numer i odpowiadające im wartość - date
            self.lotto_seria[draw_number]=draw_date



class MainWindow(QDialog):

    def show_date(self):
        self.comboBox_data.clear()
        sorted_dates=sorted(self.analiza.lotto_data.keys(),key=lambda x: datetime.strptime(x, '%d.%m.%Y'),reverse=True)
        for date in sorted_dates:
            self.comboBox_data.addItem(date)
    
    def download_numbers(self):
        date_numbers=self.comboBox_data.currentText()
        numbers=self.analiza.lotto_data.get(date_numbers)
        print(numbers)
        if numbers:
            for i in range(6):
                getattr(self, f'H{i+1}').setPlainText(numbers[i])


    def test(self):
        liczba = self.H1.toPlainText()
        licznik_wystapien = 0
        licznik = 0
        wybrana_data = self.comboBox_data.currentText()
        for data,losowanie in self.analiza.lotto_data.items():
            if data == wybrana_data:
                break
        
    def metoda_random(self):
        wyniki = set()
        while len(wyniki) < 6:
            wyniki.add(randint(1,49))
        return sorted(list(wyniki))
    
    def metoda_numpy(self):
        wyniki = numpy_random.choice(range(1, 50), size=6, replace=False)
        return sorted(wyniki.tolist())

    def metoda_pandas(self):
        wyniki = pd.Series(range(1, 50))
        wyniki = wyniki.sample(n=6, random_state=None).reset_index(drop=True)
        return sorted(wyniki)
    
    def metoda_scipy(self):
        wyniki = set()

        while len(wyniki) < 6:
            liczba = scipy.stats.randint.rvs(1, 50)
            wyniki.add(int(liczba))
        return sorted(list(wyniki))

    def generate_numbers(self):
        match self.comboBox_metoda.currentText():
            case "Random":
                numbers = self.metoda_random()
        
            case "NumPy":
                numbers = self.metoda_numpy()

            case "Pandas":
                numbers = self.metoda_pandas()

            case "SciPy":
                numbers = self.metoda_scipy()

        for i in range(6):
            getattr(self,f'L{i+1}').setPlainText(str(numbers[i]))


    def __init__(self):
        super().__init__()
        self.analiza=AnalizaLotto('http://mbnet.com.pl/dl.txt')
        self.analiza.load_lotto_data()

        loadUi(r"C:\Users\Kacper\Desktop\Pytchon_semestr_2\projekt_3\analiza_wynikow.ui",self)


        self.show_date()

if __name__=='__main__':
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    # opcje
    window.comboBox_metoda.addItem('Random')
    window.comboBox_metoda.addItem('NumPy')
    window.comboBox_metoda.addItem('Pandas')
    window.comboBox_metoda.addItem('SciPy')

    window.Pokaz_wyniki.clicked.connect(window.download_numbers)
    window.Losuj_wyniki.clicked.connect(window.generate_numbers)
    window.Pokaz_wyniki.clicked.connect(window.test)
    sys.exit(app.exec())