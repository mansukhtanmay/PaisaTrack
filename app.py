import sqlite3
from datetime import date
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title='PaisaTrack', page_icon='💰', layout='wide')
con = sqlite3.connect('finance.db', check_same_thread=False)
con.execute('CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY, date TEXT, kind TEXT, category TEXT, amount REAL, note TEXT)')
con.commit()
st.title('PaisaTrack | Personal Finance Dashboard')
st.caption('Track income, expenses and monthly spending in INR.')
with st.sidebar:
    st.header('Add transaction')
    with st.form('entry', clear_on_submit=True):
        day = st.date_input('Date', date.today())
        kind = st.selectbox('Type', ['Expense', 'Income'])
        category = st.selectbox('Category', ['Food', 'Transport', 'Shopping', 'Education', 'Bills', 'Salary', 'Other'])
        amount = st.number_input('Amount (₹)', min_value=0.01, step=1.0)
        note = st.text_input('Note')
        if st.form_submit_button('Save transaction'):
            con.execute('INSERT INTO transactions(date,kind,category,amount,note) VALUES (?,?,?,?,?)', (str(day),kind,category,amount,note))
            con.commit()
            st.success('Transaction saved')
    budget = st.number_input('Monthly expense budget (₹)', min_value=0.0, value=10000.0, step=500.0)
df = pd.read_sql_query('SELECT * FROM transactions ORDER BY date DESC, id DESC', con)
if df.empty:
    st.info('Add your first transaction using the sidebar to see your dashboard.')
else:
    months = sorted(df['date'].str[:7].unique(), reverse=True)
    month = st.selectbox('Month', months)
    view = df[df['date'].str[:7] == month].copy()
    income = view.loc[view.kind == 'Income', 'amount'].sum()
    expense = view.loc[view.kind == 'Expense', 'amount'].sum()
    a,b,c = st.columns(3)
    a.metric('Income', f'₹{income:,.2f}')
    b.metric('Expenses', f'₹{expense:,.2f}')
    c.metric('Balance', f'₹{income-expense:,.2f}')
    if budget > 0:
        st.progress(min(expense / budget, 1.0), text=f'Budget used: ₹{expense:,.0f} / ₹{budget:,.0f}')
    expenses = view[view.kind == 'Expense']
    if not expenses.empty:
        grouped = expenses.groupby('category', as_index=False)['amount'].sum()
        st.plotly_chart(px.pie(grouped, names='category', values='amount', title='Spending by category'), use_container_width=True)
        daily = expenses.groupby('date', as_index=False)['amount'].sum()
        st.plotly_chart(px.bar(daily, x='date', y='amount', title='Daily expenses'), use_container_width=True)
    st.subheader('Transactions')
    st.dataframe(view.drop(columns='id'), use_container_width=True)
    st.download_button('Export month as CSV', view.drop(columns='id').to_csv(index=False), file_name=f'transactions-{month}.csv', mime='text/csv')
    with st.expander('Delete a transaction'):
        ids = view['id'].tolist()
        chosen = st.selectbox('Transaction ID', ids)
        st.caption('IDs are shown in the transaction table below.')
        st.dataframe(view, use_container_width=True)
        if st.button('Delete selected transaction'):
            con.execute('DELETE FROM transactions WHERE id=?', (int(chosen),))
            con.commit()
            st.rerun()
