Initialize Git.
git init

Initialize DVC.
dvc init

Commit DVC configuration.
git add .
git commit -m "Initialize Git and DVC"

6. Track dataset using DVC
Add the cleaned dataset to DVC tracking.
dvc add battery_cleaned.csv

Track the generated DVC metadata using Git.
git add battery_cleaned.csv.dvc .gitignore
git commit -m "Track battery dataset using DVC"

DVC stores the actual data in its cache and creates a .dvc metadata file in your project.
7. Create a new dataset version
Modify battery.csv, for example, add another battery record:
B6,42,11.9,88,Warning

Run preprocessing again.
python preprocess.py

Track the updated dataset.
dvc add battery_cleaned.csv

Commit the new dataset version.
git add battery_cleaned.csv.dvc
git commit -m "Update battery dataset version 2"

8. View and restore dataset versions
View Git commit history.
git log --oneline

Restore the previous dataset version by checking out its Git commit.
git checkout COMMIT_ID
dvc checkout

Return to the latest version.
git checkout main
dvc checkout