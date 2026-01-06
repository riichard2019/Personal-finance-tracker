from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Transaction
from datetime import datetime

app = Flask(__name__)


app.config['SECRET_KEY'] = 'dev'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():

    transactions = Transaction.query.order_by(Transaction.date.desc()).all()

    total_income = sum(t.amount for t in transactions if t.type == 'income')


    total_expenses = sum(t.amount for t in transactions if t.type == 'expense')


    balance = total_income - total_expenses

    return render_template('index.html',
                           transactions=transactions,
                           total_income=total_income,
                           total_expenses=total_expenses,
                           balance=balance)



@app.route('/add', methods=['GET', 'POST'])
def add_transaction():

    if request.method == 'POST':
        try:

            date_str = request.form['date']
            amount = float(request.form['amount'])
            type_ = request.form['type']
            category = request.form['category']
            description = request.form.get('description', '')  # Optional field


            date = datetime.strptime(date_str, '%Y-%m-%d')


            new_transaction = Transaction(
                date=date,
                amount=amount,
                type=type_,
                category=category,
                description=description
            )


            db.session.add(new_transaction)
            db.session.commit()


            flash('Transaction added successfully!', 'success')


            return redirect(url_for('index'))

        except Exception as e:

            db.session.rollback()
            flash(f'Error adding transaction: {str(e)}', 'danger')


    return render_template('add_transaction.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_transaction(id):

    transaction = Transaction.query.get_or_404(id)

    if request.method == 'POST':
        try:

            transaction.date = datetime.strptime(request.form['date'], '%Y-%m-%d')
            transaction.amount = float(request.form['amount'])
            transaction.type = request.form['type']
            transaction.category = request.form['category']
            transaction.description = request.form.get('description', '')


            db.session.commit()

            flash('Transaction updated successfully!', 'success')
            return redirect(url_for('index'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error updating transaction: {str(e)}', 'danger')


    return render_template('edit_transaction.html', transaction=transaction)


@app.route('/delete/<int:id>')
def delete_transaction(id):
    try:

        transaction = Transaction.query.get_or_404(id)


        db.session.delete(transaction)
        db.session.commit()

        flash('Transaction deleted successfully!', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting transaction: {str(e)}', 'danger')

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)