import modules.instruments # used in from_obj() classmethod
from modules.instruments import Instrument
from datetime import datetime


class Song():
  max_len_str_attr = 25
 
  def __init__(self, title: str, artist: str, release_year: int, instrument: Instrument):
    #Validation pour __title
    if 0 <= len(title) <= self.max_len_str_attr:
      self.__title = title

    #Validation pour __artist
    if 0 <= len(artist) <= self.max_len_str_attr:
      self.__artist = artist

    #Validation pour __release_year
    current_year = datetime.now().year
    if (0 <= int(release_year) <= current_year):
      self.__release_year = release_year

    #Validation pour __instrument
    if not isinstance (instrument, Instrument):
      raise ValueError() 
    self.__instrument = instrument

  @classmethod
  def from_obj(cls, obj: dict):
    requierd_fields = ["title", "artist", "release_year", "instrument", "instrument_brand"]
    if not all(field in obj for field in requierd_fields):
      raise ValueError(f"Impossible d'instancier une chanson depuis l'objet '{obj}'")

    title = obj["title"]
    artist = obj["artist"]
    release_year = obj["release_year"]
    instrument = obj["instrument"]
    instrument_brand = obj["instrument_brand"]

    instrument_cls = getattr(modules.instruments, obj["instrument"])
    instrument = instrument_cls(instrument_brand)
    return cls(title, artist, release_year, instrument)  
  
  @property
  def title(self) -> str:
    return self.__title
  
  @property
  def artist(self) -> str:
    return self.__artist
  
  @property
  def release_year(self) -> str:
    return self.__release_year
  
  @property
  def instrument(self) -> str :
    return self.__instrument
  
  @title.setter
  def title(self, title: str):
    if not isinstance(title, str) or len(title) > self.max_len_str_attr:
      raise ValueError()
    self.__title = title

  @artist.setter
  def artist(self, artist: str):
    if not isinstance(artist, str) or len(artist) > self.max_len_str_attr:
      raise ValueError()  
    self.__artist = artist

  @release_year.setter
  def release_year(self, release_year: int):
    current_year = datetime.now().year
    if not isinstance(release_year, int) or not (0 <= release_year <= current_year):
      raise ValueError()
    self.__release_year = release_year
    
  @instrument.setter
  def instrument(self, instrument: Instrument):
    if not isinstance (instrument, Instrument):
      raise ValueError() 
    self.__instrument = instrument

  def __str__(self) -> str:
    return (
            f"Titre: {self.title}\n"
            f" Artiste: {self.artist}\n"
            f" Année de sortie: {self.release_year}\n"
            f" Instruement: {self.instrument}"
            )

  def play(self):
    print(f"Joue {self.title.ljust(self.max_len_str_attr)} solo avec", end=' ')
    self.__instrument.play()