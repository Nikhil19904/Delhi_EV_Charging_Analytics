
import streamlit as st
import mysql.connector
from mysql.connector import Error


def get_db_connection():

    try:
        connection = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            port=st.secrets["mysql"]["port"],
            database=st.secrets["mysql"]["database"],
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            connection_timeout=10
        )

        if connection.is_connected():
            return connection

        connection.close()
        return None

    except Error as e:
        st.error(f"MySQL Connection Error: {e}")

    except Exception as e:
        st.error(f"Configuration Error: {e}")

    return None


@st.cache_data(ttl=300, show_spinner=False)
def fetch_data(query, params=None):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        if connection is None:
            return None

        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params or ())

        return cursor.fetchall()

    except Error as e:
        st.error(f"Query Execution Error: {e}")
        return None

    except Exception as e:
        st.error(f"Unexpected Database Error: {e}")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            try:
                if connection.is_connected():
                    connection.close()
            except Error:
                pass
