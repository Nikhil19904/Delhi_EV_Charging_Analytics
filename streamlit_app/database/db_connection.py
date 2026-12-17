
import streamlit as st
import mysql.connector
from mysql.connector import Error


def get_db_connection():

    try:
        connection = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            port=st.secrets["mysql"]["port"],
            database=st.secrets["mysql"]["database"],
            user=st.secrets["mysql"]["username"],
            password=st.secrets["mysql"]["password"]
        )

        if connection.is_connected():
            return connection

    except Error as e:
        st.error(f"MySQL Connection Error: {e}")

    except Exception as e:
        st.error(f"Configuration Error: {e}")

    return None


def fetch_data(query, params=None):

    connection = get_db_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params or ())

        data = cursor.fetchall()

        return data

    except Error as e:
        st.error(f"Query Execution Error: {e}")
        return None

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
