# A tuple differs from a list because in a list values can be changed once the list is made but in a tuple once its made it can not be modified.

Airlines = {}

Airlines['AA'] = 'American Airlines'
Airlines['DA'] = 'Delta Airlines'
Airlines['LF'] = 'Luftansa'


print(Airlines.get('AA'))


Online = {'AA', 'DA', 'LF', 'FA'}
In_person = {'DA', 'LF', 'AA'}
print (Online - In_person)

# Duplicates are removed in a set because anything that comes out of set has to be unique.x
