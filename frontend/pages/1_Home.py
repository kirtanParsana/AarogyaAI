import streamlit as st

from utils.ui import configure_page, render_home, render_sidebar


configure_page("Home")
render_sidebar("Home")
render_home()

