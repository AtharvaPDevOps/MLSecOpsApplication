pip install -r requirements.txt
python app.py
#run the test file
python -m unittest discover -s tests -v

#Upload your project- repo name -Monitoring_CI_CD
#Configure Git if not already configured:
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

git init
git add .
git commit -m "Initial commit: Monitoring ML CI CD"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Monitoring_CI_CD.git
git push -u origin main


1. Open your GitHub repository.
2. Click the Actions tab.
3. Find Monitoring ML CI Pipeline.
4. Click the latest workflow execution.
5. Open build-and-test.

you should see 5 steps
Expected result: All steps successful

#for automatic execution add this line in app.py
print("GitHub Actions CI Pipeline Executed")

git add .
git commit -m "Update monitoring application"
git push origin main
