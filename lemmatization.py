import nltk
nltk.download('gutenberg')
nltk.download('wordnet')
from nltk.stem import WordNetLemmatizer
from nltk.corpus import gutenberg
lem = WordNetLemmatizer()
words = [word.lower() for word in gutenberg.words('shakespeare-caesar.txt') if word.isalpha()]
uniquewords = sorted(set(words))
print(f'Разных слов: {len(uniquewords)}')
defaultlemmas = [lem.lemmatize(word) for word in uniquewords]
verblemmas = [lem.lemmatize(word, pos='v') for word in uniquewords]
print(f"Лемм по умолчанию: {len(set(defaultlemmas))} | лемм с pos='v': {len(set(verblemmas))}")
differentforms = []
for defaultlemma, verblemma in zip(defaultlemmas, verblemmas):
    if len(differentforms) == 10:
        break
    elif defaultlemma != verblemma:
        differentforms.append((defaultlemma, verblemma))
print(f"Различаются, например: {differentforms}")
