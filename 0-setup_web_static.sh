#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static

# Install Nginx if not already installed
if ! command -v nginx > /dev/null 2>&1; then
    apt-get update -y
    apt-get install -y nginx
fi

# Create the folders
mkdir -p /data/web_static/releases/test/
mkdir -p /data/web_static/shared/

# Create a fake HTML file
cat > /data/web_static/releases/test/index.html << 'EOF'
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
EOF

# Create the symbolic link (delete and recreate every time)
rm -rf /data/web_static/current
ln -s /data/web_static/releases/test/ /data/web_static/current

# Give ownership of /data/ to ubuntu
chown -R ubuntu:ubuntu /data/

# Update Nginx config
CONFIG="/etc/nginx/sites-available/default"
if ! grep -q "location /hbnb_static" "$CONFIG"; then
    sed -i '0,/^\s*server_name .*/s//&\n\n\tlocation \/hbnb_static {\n\t\talias \/data\/web_static\/current\/;\n\t}/' "$CONFIG"
fi

# Restart Nginx
service nginx restart

exit 0
