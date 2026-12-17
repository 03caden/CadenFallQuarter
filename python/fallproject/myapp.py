# import the Flask library into this file
from flask import Flask, render_template

reportcard =[
    {
     "name": "conomic",
     "grade": "a",
     "research": ".."  
    },
    {
     "name": "Legal",
     "grade": "a",
     "research": ".."   
    },
    {
      "name": "Environmental",
      "grade": "a",
      "research": "..."  
    },
    {
     "name":"Philanthropic",
     "grade":"a",
     "research": ".."
     }
]

# Create a new Flask app named "app"
app = Flask(__name__)

#    Create a home page for our flask app (website)
@app.route('/') # the route for the home page
def Index():
    return render_template('index.html') # render the index.html file in the Templates folder

@app.route('economic') # the route for the home page
def economic():
    return render_template('economic.html')

@app.route('philanthropy') # the route for the home page
def philanthropy():
    return render_template('philanthropy.html')

@app.route('ethical') # the route for the home page
def ethical():
    # loop through every dictionary in the reportcard list
    for pillar in reportCard:
        # check if this is the "ethical" dictionary
        if pillar ["name"] == "ethical":
            #send only the ethical dictionary to ethcial.html
            return render_template("ethical.html", pillar = pillar)
    

    return render_template('ethcial.html')

@app.route('legal') # the route for the home page
def legal():
    return render_template('legal.html')

if __name__ == '__main__':
    app.run(debug=True) # run the app in debug mode so we can see errors in the terminal