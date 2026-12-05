#!/bin/bash

# define the service you want to query in this var
SERVICE="ufw"

# check if it's running
if systemctl is-active --quiet "$SERVICE"; then

    # if running
    echo "$SERVICE is running"

else

    # if not running
    echo "$SERVICE is NOT running."

    # display the status of the service for troubleshooting
    systemctl status "$SERVICE" --no-pager

fi

# don't forget to update permissions with chmod...