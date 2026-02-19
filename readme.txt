I needed a way to batch clean images without having to use command line tools every single time. This program is a lightweight tool for stripping EXIF metadata from images to ensure privacy before sharing.

It can batch process, and no data leaves your machine. I built it for ubuntu, so if you use it anywhere else, I can't guarantee it works.


Python 3
Tkinter for the drag and drop GUI
Pillow image processing

To install:

# Clone the repo
git clone https://github.com/your-username/photocleaner.git
cd photocleaner

# Create and activate the environment
python3 -m venv image_env
source image_env/bin/activate

# Install dependencies
pip install -r requirements.txt


**SET YOUR OUTPUT INSIDE OF PYTHON**

In line 11, change the output to whatever directory you want. A new folder will be added to that location for your output files.



To use:

run the script inside your virtual environment

python3 photocleaner.py


p2csv.py and csv2p.py in the scripts folder are methods of converting jpg to csv, and csv to jpg as two different steps.
