from modules.song import Song
from typing import Iterator
import csv, json, random


class Playlist():
  def __init__(self, name: str, songs: list[Song]):
    if name.startswith("Playlist-"):  
      self.__name = name
    self.__songs = {song.title: song for song in songs}

  @classmethod
  def from_csv(cls, name: str, csv_path: str):
    songs = []
    with open(csv_path) as csvFile:
      reader = csv.DictReader(csvFile)
      for row in reader:
        song = Song.from_obj(row)
        songs.append(song)

    return cls(name, songs)
      
  @classmethod
  def from_json(cls, name: str, json_path: str):
    songs = []
    with open (json_path) as jsonFile:
      data = json.load(jsonFile)
      for song_data in data:
        song = Song.from_obj(song_data)
        songs.append(song)

    return cls(name, songs)
  
  @property
  def name(self) -> str:
    return self.__name
  
  @property
  def songs(self) -> dict[str, Song]:
    return self.__songs
  
  @name.setter
  def name(self, name: str):
    if name.startswith("Playlist-"):
      self.__name = name
  
  @songs.setter
  def songs(self, songs: list[Song]):
    self.__songs = {song.title(): song for song in songs}

  def __iter__(self) -> Iterator[Song]:
    return iter(self.songs.values())


  def __add__(self, song: Song):
    if not isinstance(song, Song):
      raise TypeError(f"Impossible d'ajouter une chanson de type {type(song)}.")
    self.songs[song.title] = song
    return self
  
  def __sub__(self, song_title: str):
    if song_title in self.songs:
      del self.songs[song_title]
    return self

  def play_all(self, rdm_mode: bool =False):
    mode = "aléatoire" if rdm_mode else "standard"
    print(f"Lecture de {self.name} ({len(self.songs)} chansons en mode {mode})")

    playlist = list(self.songs.values())
    if rdm_mode:
      random.shuffle(playlist)
    
    for song in playlist:
      song.play()
  