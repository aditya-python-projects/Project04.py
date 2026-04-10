portfolio-website/

      app.py
      templates/
         index.html
         projects.html
         contact.html

       static/
           style.css  


from flask import Flask, render_template, request, redirect

app = Flask(__name__)

#Home Page
@app.route('/')
def home():
   return render_template('index.html') 

#Project Page
@app.route('/projects')   
def projects():
    project_list = [{"name": "Whatsapp Automation", "desc": "Send messages automatically"},
    {"name": "AI Chatbot", "desc": "Smart chatbot using Python"},
    {"name": "Web Scraper", "desc": "Extract data from websites"}]
    return render_template('projects.html', projects=project_list)

#Contact Page
@app.route('/contact', methods=['GET', 'POST'])  
def contact():
    if request.method == 'POST':
        name = request.form['name']
        message = request.form['message']
        print(f"Message from {name}: {message}")  
        return redirect('/')
    return render_template('contact.html') 

if __name__=='__main__':
    app.run(debug=True)       