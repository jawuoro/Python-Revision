countries={'kenya':'nairobi', 'uganda':'kampala', 'tanzania':'dodoma', 'ethiopia':'addis', 'nigeria':'lagos'}
countries.update({'zim':'harare'})
print(countries)
countries['tanzania']='dar'
print(countries)
countries.pop('kenya')
print(countries)
print(countries.keys())
print(countries.values())