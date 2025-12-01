import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn as sk

data_24_25 = pd.read_excel('C:\\Users\\matte\\OneDrive\\Desktop\\università\\B_E_F_data\\group_project\\Dati_Saverio.xlsx')
data_23 = pd.read_excel('C:\\Users\\matte\\OneDrive\\Desktop\\università\\B_E_F_data\\group_project\\Dati_Saverio_23.xlsx')

print(type(data_23))
print(data_23.head())
print(data_23.columns)

df = pd.DataFrame(data_23)
#print(df.head())

#plt.plot(df.loc[:,2024], 'ko--', color = 'k')
#plt.show()

#now we want to create a df where we have all the observations in a column 

#print('MAGGIO' + '2024')
time = np.hstack([df.loc[:, 'ORDINI'] + '_2023', df.loc[:, 'ORDINI'] + '_2024', df.loc[:, 'ORDINI'] + '_2025'])
Orders = np.hstack([df.loc[:, 2023], df.loc[:, 2024], df.loc[:,2025]])
#print(time, '\n', Orders)
#print(['2024' * 12])

df1 = pd.DataFrame({'time' : time, 'Orders' : Orders}, index = np.arange(36)) #36 because DICEMBER_2025 is in the df but has no value
#, '2024' : df.loc[:, 2024], '2025' : df.loc[:, 2025]
print(df1.head())

plt.plot(df1.loc[:, 'Orders'], 'ko--')
plt.show()


