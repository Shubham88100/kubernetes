from flask import Flask,render_template ,jsonify
from connection import coll
import os

PORT=os.environ.get('PORT', 8000)

app=Flask(__name__)

@app.route('/')
def index():
    return jsonify({'message':'Backend is running'})

@app.route('/api/get')
def api():
    names=coll.find()
    result =[]
    for name in names:
        result.append(name['value'])
        
    result = {
        'data':result
    }    
    return jsonify(result)

@app.route('/api/add/<names>')
def add(names):
    coll.insert_one({'value':names})
    return jsonify({'message':f'{names} Added'})
    

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=PORT,debug=True)
