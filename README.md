Coastal Erosion and Flooding Trend Analysis for the Southwest Coast using
Machine Learning

Aim

The aim of this project is to use historical data from reliable sources such as southwest
coastal monitoring or NASA Landsat satellites to identify trends on coastal erosion and
flooding along the southwest coastline. This will be achieved by using machine learning,
to train a model on this data to then predict the erosion and flooding risks. We can then
use the predicted data and classification to identify the high, medium, and low risk
areas. I hypothesize that the machine learning model will be able to plot and show
erosion and flooding zones with an associated classification of risk to them using
historical data.

Introduction

Coastal erosion and flooding are constant issues that are faced globally and due to
rising sea levels and increased storm activity, these problems are expected to become
more frequent. These weather events cause massive economic damages, loss of
human life, and damage to the coasts resulting in loss of land. As these problems are
increasing the scientific community and fields should be looking for effective solutions.
One promising approach that has been used is by accurately predicting where coastal
erosion and flooding are most likely to occur, this will then allow for the council or
relevant people which would then prevent said issues.

For our project we will be focusing on more of the Exeter to Torquay area, this allows us
to then look at more data and areas that are of particular interest, so we can make a
report which predicts risky areas and provides well-supported data to back it up. We
can also use datasets from southwest coastal monitoring, to provide detailed
information of wave height, tidal range, and shoreline change.

Overall, this research is not just interesting but also valuable to explore especially given
the upcoming climate threats, as the predictions that could be made could potentially
save land, homes, and even potentially people’s lives when flooding occurs.

Method

For the method, I followed several steps to create and train a machine learning tool for
coastal risk prediction. I began with general research, which allowed me to see usage of
machine learning tools to predict coastal erosion and flooding events, this primarily
allowed us to see how they used classification to report it, and how they plotted the
data, whether this would be on a map, or on a graph.

Data collection is a crucial part for our machine learning tool this is when I used the two
main sources of datasets which has historical data of coastal lines. These two datasets
are southwest coastal monitoring which is a regional program that have been collecting
comprehensive coastal datasets since 2006, and NASA Landsat satellite data which
has a variety of data portals which are often used for similar purposes such as earth
observation, aiding search and rescue and helping farmers optimise crop yields.

I think that python would be the most effective programming language to use for this as I
have a large selection of modules that allow me to put data into several graphs and
allows me to manipulate the data to clean and merge it so its easier for the program to
read. We can also use python for classification to sort out our predicted data. I did this
by categorising them into three groups: high, medium, and low risk. This will be based
on the values given for wave and tidal height. When talking to my supervisor about how
to approach this, I was recommended on using ChatGPT 3o GenAI tool to help me with
correcting and altering my code, of which I did. (Declaration at bottom of report)

For the machine learning model, we have two models that we can use, LSTM or Random
Forest. LSTM is a model that uses logic gates to generate predictions, this model is
often used for speech recognition and chatbots. Whereas we have random forest which
uses decision trees to improve accuracy and to make predictions, this is used for fraud
detection and stock predictions. Whilst LSTM is a powerful model to use for this, I am
personally not going to be using it in this project however another student is doing the
same project, but using the LSTM approach, which allows us to collaborate and have a
good comparison between the two models.

The last step is the creation of our report, which means that we need to have a way to
visualise the predicted data. The best way to do this is via a line graph which compares

predicted and actual wave height, then plotting the actual data on the map, as well as
plotting the predicted data on the map. The graph allows us to monitor the model’s
accuracy on the predicted data.

Results and discussion

The machine learning model, random forest provided results with both areas for
improvement, and a bunch of well predicted data. I should mention that to get to the
point where I could predict the data I needed to merge and clean out the data
automatically, so I created a python script to then complete this task, giving me clear
and precise data which is sorted into descending chronological order.

Python served as the primary programming language throughout the project, due to how
easy it is to use and the multiple different libraries available to us. The libraries that I
know I will be using will be Matplotlib which allows us to create visualisation tools such
as graphs, as well as scikit-learn for building, training, and altering the random forest
model.

The model was able to give us the trend in wave height over time between 2021 and

    This is visualised in Figure 1, which is a line graph comparing the actual to
    predicted wave height for the period given.

Figure 1: Line graph comparing predict and actual wave heights

<img width="1555" height="744" alt="image" src="https://github.com/user-attachments/assets/de06fa8b-c51c-45ee-9516-a6e426b210fd" />

The model’s prediction is around 80% accuracy which I believe is appropriate for what
we are trying to achieve. This is because the actual wave height had outliers which is
expected to happen, so it is impossible to have a model that is 100% accurate on its
predicted wave height.

To show the outliers we use a scatter graph to show us at which points the outliers
occurred, I personally think the scatter graph could be improved on due to it being hard
to read, however it still works as a basic tool too see when the outliers happen in
predicted data and in the actual data.

Now for the next part of the report we need to use the classification, to categorise the
data into 3 sections, as high if greater than 1.5 significant wave height, medium if
greater than 0.8 and low if anything below that. Relatively we can then color code them
with high being red, medium being orange and low being green, which can then be
plotted onto a map of the area. The map that we have made shows us a circle
containing a bunch of low risk areas, and a low amount of medium risk areas, with the
plotted points being in a pattern along the shore but there seems to be a focus point in a
specific area, which we should expect to be a buoy.

Figure 2 : Predicted results plotted onto a map of the southwest with classification

<img width="1371" height="973" alt="image" src="https://github.com/user-attachments/assets/5bfc140d-a1e1-4e23-82a4-ae58ef4fa7df" />

Conclusion

In conclusion the primary objective of this project was to use machine learning to
predict coastal erosion along the southwest coastline. By using datasets from reliable
sources and python along with libraries, we were able to build and train a random forest
model to predict and plot areas on the map with the respective colour coded risk to
them. The model performed well in predicting the general trend of wave height over
time, when compared to actual data however the actual data had more outliers,
showing that the model does not consider weather and seasonal periods with harsh
weather.

Although the random forest model is not perfect, we had a good result in accuracy
which means that we showed that machine models using older data can help in
decision making in environmental planning. We also managed to display this in a report-
like structure, so when the python script ends it creates a new file full of predicted data,
along with all three graphs, the line of actual vs predicted, the scatter graph and the
plotting onto the map using latitude and longitude.

Additionally in the future we could work on a collaboration with the other student using
the LSTM model the project could potentially expand combining approaches to yield
better results. We could also consider environmental variables such as wind speed,
rainfall, and storm surge data, and getting more data to work around Exeter instead of
just around the Torbay area.

Overall, the project shows the possibilities of using machine learning in predicting data
and, I have given a solid foundation for further development in predicting climate data.

References

[1] National Coastal Monitoring. "Map Viewer and Catalogue." Southwest Coastal
Monitoring. Accessed: 23/01/25. [Online]. Available:
https://southwest.coastalmonitoring.org/

[2] NASA. "Data." Landsat Science. Accessed: 23/01/2025. [Online]. Available:
https://landsat.gsfc.nasa.gov/data/

[3] Python. "Libraries." Python Documentation. Accessed: 20/03/2025. [Online].
Available: https://docs.python.org/3.13/library/index.html

[4] ChatGPT, "Random Forest Model," Feb. 20, 2025.

Reflection

This project has given me a wide range of technical and professional skills, that I believe
will be valuable in the future. The Technical skills I believe I have gained from this project
includes that I have improved my programming ability, primarily using the python
programming language, especially when manipulating and cleaning data and creating
data visualisation such as graphs. I also think that learning how to use websites such as
south-west coastal monitoring to get data within a section and then filtering the data
under the format we need will also be useful in the future. I think that developing and
learning filtering techniques to refine the data merge script helped me understand
challenges when it comes to data, of their outliers and constant issues including
missing data. Seeming as this is the first machine learning model that I have ever
developed the implementation of the random forest model gave me first hand learning
experience in training and evaluating machine learning algorithms.

Professionally I have developed a better understanding of using skills such as time
management to help me manage when to do the project and when to do write up or
research on the topic. Having a supervisor also came to be a massive benefit to me, as I
used it to stay on track and as it was my first time creating a machine learning model, I
think that having someone giving me feedback and to tell me to alter parts of the project
or if I have done something wrong was useful. Being able to explain my progress each
week also helped me reflect regularly on how to approach the project and how to
improve it. Within the supervisor meetings having another student who is doing the
project but using a different machine learning model also helped me, as we can
communicate findings in data and compare methods.

This project is genuinely interesting, as I can use computer science, which is an area I
am interested in, and put it into a real-life scenario to solve a problem which affects a
lot of people like climate change and coastal risk.

Student declaration

This assessment is AI-supported. I acknowledge the following uses of GenAI tools in
this assessment.

I have used GenAI tools to help me to correct my computer code, when creating python
code for the random forest model.

I declare that I have referenced the use of GenAI outputs within my assessment, in line
with the University’s referencing guidelines.
