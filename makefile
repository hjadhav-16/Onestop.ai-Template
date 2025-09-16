# Set the Python interpreter
PYTHON=python3

# Set the virtual environment directory
VENV=.venv

# Set the source file directory
SRC_DIR=.

# Set the app file
APP=$(SRC_DIR)/app.py

PORT=8501

# Set any additional requirements files
REQUIREMENTS=requirements.txt

# Set the Streamlit command
STREAMLIT=streamlit run

# Setup virtual environment
$(VENV):
	$(PYTHON) -m venv $(VENV)

# Install requirements
install: $(VENV)
	$(VENV)/bin/pip install -r $(REQUIREMENTS)

# Run the Streamlit app
run:
	$(VENV)/bin/$(STREAMLIT) $(APP) --server.port=$(PORT) --server.address=0.0.0.0

# Clean up
clean:
	rm -rf $(VENV) __pycache__ *.egg-info

# Set up, install dependencies, and run the app
all: clean install run