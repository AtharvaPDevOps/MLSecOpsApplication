Set your Git username and email.
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

Check Git configuration.
git config --list

Initialize Git repository.
git init

Stage all project files.
git add .

Commit the files.
git commit -m "Initial commit: Heat Wave Monitoring System"

Create an empty GitHub repository named `HeatWave_Monitoring` through GitHub.
Connect local repository to GitHub.
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/HeatWave_Monitoring.git

Upload project to GitHub.
git push -u origin main

*Authentication:* Complete GitHub browser sign-in when prompted. For HTTPS password prompts, use a Personal Access Token, not your GitHub account password.

## 3. Modify Files and Create Two Commits (Q3)
After modifying `main.py`, stage and commit the first change.
git add main.py
git commit -m "Add heatwave completion message"

Modify `main.py` again and create the second commit.
git add main.py
git commit -m "Add total record count"

View commit history.
git log

View compact commit history.
git log --oneline

## 4. Create Branch and Merge (Q4)
Create and switch to a new branch.
git checkout -b model-development

Modify `README.md` and add the model development details.
Stage and commit the README changes.
git add README.md
git commit -m "Update README for model development"

Switch back to main branch.
git checkout main

Merge the development branch into main.
git merge model-development

Push updated main branch to GitHub.
git push origin main

View available branches.
git branch

View graphical commit history.
git log --oneline --all --graph

## 5. Clone Repository and Add New Python File (Q5)
Move to the parent directory.
cd ..

Clone the existing GitHub repository.
git clone https://github.com/YOUR_USERNAME/HeatWave_Monitoring.git

Enter the cloned repository.
cd HeatWave_Monitoring

Create a new Python file named `urine_monitoring.py` and add your Python code.

Stage the new file.
git add urine_monitoring.py

Commit the changes.
git commit -m "Add urine test monitoring program"

Push changes to GitHub.
git push origin main

## 6. Useful Git Commands
Check modified and staged files.
git status

View connected GitHub repositories.
git remote -v

Download latest changes from GitHub.
git pull origin main

Switch branches.
git checkout branch-name
git branch -d model-development
