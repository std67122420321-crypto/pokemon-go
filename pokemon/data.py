pokemon_types = [
  'Water','Fire','Gass','Flying','Rock','Ground',
  'Steel','Electric','Fairy','Ghost','Dark','Dragon','Ice',
  'Bug','Fighing','Poison','Psychic','Normol'
]

from pokemon.models import Type
types = [Type(name=type) for type in pokemon_types]