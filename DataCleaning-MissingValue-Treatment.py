#!/usr/bin/env python
# coding: utf-8

# # Loading Dataset

# In[9]:


import pandas as pd


# In[10]:


pd.__version__


# In[11]:


emp = pd.read_excel(r"C:/Users/smak_/Desktop/NareshITechnologies/EDA-Aug25th/my-work/EDA-mywork-Aug28th/Rawdata.xlsx")


# In[12]:


emp


# In[13]:


id(emp)


# In[14]:


emp.columns


# In[15]:


emp.shape


# In[16]:


emp.head()


# In[17]:


emp.tail()


# In[18]:


emp.info()


# In[19]:


emp


# In[20]:


emp.isnull()


# In[21]:


emp.isna()


# In[22]:


emp.isnull().sum()


# # DATA CLEANING OR DATA CLEANISING

# In[23]:


emp


# In[24]:


emp["Name"]


# In[27]:


emp['Name'] = emp['Name'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[26]:


emp['Name']


# In[28]:


emp


# In[29]:


emp['Domain']


# In[30]:


emp['Domain'] = emp['Domain'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[31]:


emp['Domain']


# In[32]:


emp


# In[34]:


emp['Age']


# In[35]:


emp['Age'] = emp['Age'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[36]:


emp['Age']


# In[37]:


emp['Age'] = emp['Age'].str.extract('(\\d+)') # r(r'(\\d+))


# In[38]:


emp['Age']


# In[39]:


emp


# In[40]:


emp['Location']


# In[41]:


emp['Location'] = emp['Location'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[42]:


emp['Location']


# In[43]:


emp


# In[44]:


emp['Salary']


# In[45]:


emp['Salary'] = emp['Salary'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[46]:


emp['Salary']


# In[47]:


emp


# In[48]:


emp['Exp']


# In[49]:


emp['Exp'] = emp['Exp'].str.extract('(\\d+)') # r(r'(\\d+))


# In[51]:


emp['Exp']


# In[52]:


emp


# In[53]:


clean_data = emp.copy()


# In[54]:


clean_data


# # Applying EDA Technique

# Missing values treatment for numerical data

# In[55]:


clean_data


# In[56]:


clean_data.isnull().sum()


# In[57]:


clean_data['Age']


# In[58]:


import numpy as np


# In[59]:


clean_data['Age'] = clean_data['Age'].fillna(np.mean(pd.to_numeric(clean_data['Age'])))


# In[60]:


clean_data['Age']


# In[61]:


clean_data


# In[62]:


clean_data['Exp']


# In[64]:


clean_data['Exp'] = clean_data['Exp'].fillna(np.mean(pd.to_numeric(clean_data['Exp'])))


# In[65]:


clean_data['Exp']


# In[66]:


clean_data


# Missing value treatment for categorical data

# In[67]:


clean_data['Location'].isnull().sum()


# In[68]:


clean_data['Location']


# In[70]:


clean_data['Location'] = clean_data['Location'].fillna(clean_data['Location'].mode()[0])


# In[71]:


clean_data ['Location']


# In[72]:


clean_data


# In[74]:


emp.info()


# In[75]:


clean_data.info()


# In[76]:


clean_data['Age'] = clean_data['Age'].astype(int)


# In[78]:


clean_data.info()


# In[79]:


clean_data['Salary'] = clean_data['Salary'].astype(int)


# In[82]:


clean_data.info()


# In[83]:


clean_data['Exp'] = clean_data['Exp'].astype(int)


# In[85]:


clean_data.info()


# How to convert to Category

# In[87]:


clean_data['Name'] = clean_data['Name'].astype('category')
clean_data['Domain'] = clean_data['Domain'].astype('category')
clean_data['Location'] = clean_data['Location'].astype('category')


# In[88]:


clean_data.info()


# In[89]:


clean_data.to_csv('clean_data.csv')


# In[91]:


import os
os.getcwd()


# In[93]:


clean_data


# In[ ]:




