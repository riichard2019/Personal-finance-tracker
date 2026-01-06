
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Transaction(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    amount = db.Column(db.Float, nullable=False)

    category = db.Column(db.String(50), nullable=False)

    type = db.Column(db.String(10), nullable=False)

    description = db.Column(db.String(200))


    def __repr__(self):
        return f'<Transaction {self.type}: ${self.amount} - {self.category}>'