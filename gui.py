import functions
import FreeSimpleGUI as GUI

label = GUI.Text("Add a todo item")
input_user = GUI.InputText("Enter todo")
add_button = GUI.Button("Add")

window = GUI.Window("My Todo App",[[label], [input_user, add_button]])
window.read()
window.close()