
#Develop a program to implement the Naive Bayesian Classifier considering Olivetti Face Dataset for training .Compute the accuracy ,considerng a few test data
#import neccesary libraries
import numpy as np
from sklearn.datasets import fetch_olivetti_faces
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

#Load the Olivetti Face dataset
data = fetch_olivetti_faces(shuffle=True,random_state=42)

#features(images flattened to vectors ) and target (person labels)
x=data.data
y=data.target

#Split the data into training and testing sets(70% training ,30% testing)
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.3,random_state=42)

#Create and train a Naive Bayes Classifierx
nb_classifier = GaussianNB()
nb_classifier.fit(x_train,y_train)
#Predict the labels for the test set
y_pred = nb_classifier.predict(x_test)

#Evaluate the accuracy of the classifier
accuracy = accuracy_score(y_test,y_pred)
print(f'Accuracy of the Naive Bayes Classifier : {accuracy*100:.2f}%')

#Example :Classify a new Test sample(you can modify the sample values)
#Randomly select a sample from the test set got demonstration
sample_index = 50
new_sample = x_test[sample_index].reshape(1,-1) #Reshape to match the expected input format

#Predict the class of the new sample
new_prediction = nb_classifier.predict(new_sample)

#Display the prediction result(Person ID)
print(f'Predicted person ID for the new Sample:{new_prediction[0]}')