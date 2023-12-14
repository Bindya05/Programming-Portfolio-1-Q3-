CSC1034: Practical 2
--------------------------
This package is built as part of the CSC1034: Practical 3

This application is used to display the PageRank of websites. this is done by taking the URLs of websites from a text
file and entering them in to a graph created using a dictionary with the key being one website and the values being all
the URLs attached to it via edges. it then is able to print the number of nodes and edges in the graph. Then we are 
able to pick our option for the page rank either stochastic or distribution.

The program file **page_rank.py** contains all the functions used to create the graph and run the page rank program.
The functions in this file include:
- **load_graph** - Uses pythons built in dictionaries in order to display a graph that the URLs are loaded into with 
keys being one URL and the value being all the URLs that link to that node in the graph. This will be used in the next
functions
- **print_stats** - This function is used to show the number of nodes and edges in the graph created using the previous
funtion (load_graph). It then prints it to the user
- **stochastic_page_rank** - This version of the page rank will estimate the page rank of the graph with a random choice
of node and a chose number of repeats done through passing the argument into the terminal using "-r 100" this would be
100 repeats. It shows the top 20 URLs that are visited the most times and the number of times its visited.
- **distribution_page_rank** - This is similar to the last one however instead of saying how many times it is visited it
shows the probability that i sight will be selected in the given amount of repeats, it shows the top 20 result to the
user

The arguments that the user can pass in include:
- **description** - This will show the description of what the algorithm does
- **datafile** - this allows the user to input what datafile the program will get the URLs from
- **-m** - this allows the user to choose either to use the stochastic page rank or the distribution page rank by
writing either stochastic or distribution when running the argument from the terminal after -m
- **-r** - allows the user to pass in the amount of times the user wants to the walker to repeat
- **-s** - is the number of steps the walker will take
- **-n** - allows us to show how many results are shown to the user after the page rank is done

--------------------------------------
Code Optimisation:

Some strategies that I have applied is trying to keep the lines of code to a minimum meaning the execution of the code
to a minimum, this is done on lines 63 or 97 by keeping the for loop on the same line less lines of code are being run
meaning the execution time is reduced, this would affect the Big O notation of the algorithm therefore making it more 
efficient.

Other techniques i could have used but was un able to initialise would be using things like built-in functions for the
graph in order to reduce the amount of loops required therefore drastically reducing the Big O notation of the
algorithm. I found it difficult to try and implement code optimisation techniques because of the way i set up my code 
to read from a dictionary instead of a library with built-in functions
