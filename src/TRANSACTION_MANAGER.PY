from database import connect_db

class TransactionManager:

    def add_transaction(self, amount, category, t_type, date):

        db = connect_db()
        cursor = db.cursor()

        query = """
        INSERT INTO transactions (amount, category, type, date)
        VALUES (%s,%s,%s,%s)
        """

        cursor.execute(query,(amount,category,t_type,date))

        db.commit()

        print("Transaction added successfully")



    def view_transactions(self):

        db = connect_db()
        cursor = db.cursor()

        cursor.execute("SELECT * FROM transactions")

        data = cursor.fetchall()

        for row in data:
            print(row)