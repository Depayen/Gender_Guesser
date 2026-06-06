from sklearn import tree

#List of specifications, ie height, weight and shoe size
X = [[181,80,44],[177,70,43],[160,60,38],[154,54,37],[166,65,40],[190,90,47],[175,64,39],[177,70,40],[159,55,37],[171,75,42],[181,85,43],[195,85,49]]
#List of labels that will be paired with the lists of specs
Y = ['male','female','female','female','male','male','male','female','male','female','male','male']

#Creating a decision tree and training it on the data
clf = tree.DecisionTreeClassifier()
clf = clf.fit(X,Y)

userSpecs = []

#take users data and the program will attempt to predict their sex
height = input("What is your height? (cm) ")
userSpecs.append(height)

weight = input("What is your weight? (kg) ")
userSpecs.append(weight)

shoe = input("What is your shoe size? (EU) ")
userSpecs.append(shoe)

#Using input data from the user and the clf will predict the users sex
prediction = clf.predict([userSpecs])
print("You are " + prediction)
print(userSpecs)