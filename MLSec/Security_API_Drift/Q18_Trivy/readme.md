pip install -r requirements.txt
docker build -t satellite-monitor:1.0 .
docker images
docker run -d --name satellite-container -p 5000:5000 satellite-monitor:1.0
docker ps

1. Open the official Trivy GitHub Releases.
2. Download the latest trivy_x.xx.x_windows-64bit.zip release.
3. Extract the ZIP file.
4. Locate trivy.exe.
5. Add the extracted folder to your Windows PATH, or open PowerShell directly inside that folder.
The official Trivy installation guide documents this Windows installation method. 
Trivy+1


Verify installation:
trivy --version


If you haven't added Trivy to PATH, run:
.\trivy.exe --version


Step 6. Scan the Docker image(make sure docker desktop is running)
trivy image satellite-monitor:1.0

Display only HIGH and CRITICAL vulnerabilities:
trivy image --severity HIGH,CRITICAL satellite-monitor:1.0
trivy image satellite-monitor:1.0 > vulnerabilities.txt
trivy image --format json --output report.json satellite-monitor:1.0