from flask import Flask, render_template, jsonify
import os
import platform
import shutil
import getpass
import socket

app = Flask(__name__)


def get_backup_data():

    backup_time = "N/A"
    backup_size = "N/A"
    verification = "N/A"

    if os.path.exists("backup_history.log"):

        with open("backup_history.log", "r") as file:

            lines = file.readlines()

        for line in reversed(lines):

            if "Backup Time" in line:
                backup_time = line.split(":",1)[1].strip()

            elif "Backup Size" in line:
                backup_size = line.split(":",1)[1].strip()

            elif "Verification" in line:
                verification = line.split(":",1)[1].strip()

            if (
                backup_time != "N/A"
                and backup_size != "N/A"
                and verification != "N/A"
            ):
                break

    return backup_time, backup_size, verification

def get_backup_history():

    history = []

    if os.path.exists("backup_history.log"):

        with open("backup_history.log", "r") as file:

            lines = file.readlines()

        current = {}

        for line in lines:

            line = line.strip()

            if line.startswith("Backup Time"):
                current["time"] = line.split(":", 1)[1].strip()

            elif line.startswith("Backup Size"):
                current["size"] = line.split(":", 1)[1].strip()

            elif line.startswith("Verification"):
                current["verification"] = line.split(":", 1)[1].strip()

            elif line.startswith("========================================"):

                if (
                    "time" in current
                    and "size" in current
                    and "verification" in current
                ):

                    history.append(current)

                    current = {}

    return history[::-1]

def get_restore_history():

    history = []

    if os.path.exists("restore_history.log"):

        with open("restore_history.log", "r") as file:
            lines = file.readlines()

        current = {}

        for line in lines:

            line = line.strip()

            if line.startswith("Restore Time"):
                current["time"] = line.split(":", 1)[1].strip()

            elif line.startswith("Backup File"):
                current["backup"] = line.split(":", 1)[1].strip()

            elif line.startswith("Status"):
                current["status"] = line.split(":", 1)[1].strip()

            elif line.startswith("Verification"):
                current["verification"] = line.split(":", 1)[1].strip()

            elif line.startswith("========================================"):

                if (
                    "time" in current
                    and "backup" in current
                    and "status" in current
                    and "verification" in current
                ):

                    history.append(current)

                    current = {}

    return history[::-1]

def get_statistics():

    backup_history = get_backup_history()

    total_backups = len(backup_history)

    total_restores = 0

    if os.path.exists("restore_history.log"):

        with open("restore_history.log", "r") as file:

            lines = file.readlines()

        for line in lines:

            if line.startswith("Restore Time"):

                total_restores += 1

    total_size = 0

    success_count = 0

    for backup in backup_history:

        size = backup["size"].replace("KB", "").replace("K", "").strip()

        try:

            total_size += float(size)

        except:

            pass

        if backup["verification"] == "PASSED":

            success_count += 1

    if total_backups > 0:

        success_rate = round((success_count / total_backups) * 100)

    else:

        success_rate = 0

    return total_backups, total_restores, success_rate, total_size

def get_system_info():

    hostname = socket.gethostname()

    os_name = platform.system() + " " + platform.release()

    current_user = getpass.getuser()

    total, used, free = shutil.disk_usage("/")

    disk_usage = round((used / total) * 100)

    free_space = round(free / (1024**3), 1)

    return {

        "hostname": hostname,

        "os": os_name,

        "user": current_user,

        "disk_usage": f"{disk_usage}%",

        "free_space": f"{free_space} GB"

    }

def get_recent_events():

    events = []

    if os.path.exists("backup_history.log"):

        with open("backup_history.log", "r") as file:

            lines = file.readlines()

        current_time = ""

        for line in lines:

            line = line.strip()

            if line.startswith("Backup Time"):

                current_time = line.split(":",1)[1].strip()

            elif line.startswith("Verification"):

                status = line.split(":",1)[1].strip()

                events.append({

                    "type":"Backup",

                    "time":current_time,

                    "status":status

                })

    if os.path.exists("restore_history.log"):

        with open("restore_history.log","r") as file:

            lines = file.readlines()

        current_time=""

        for line in lines:

            line=line.strip()

            if line.startswith("Restore Time"):

                current_time=line.split(":",1)[1].strip()

            elif line.startswith("Verification"):

                status=line.split(":",1)[1].strip()

                events.append({

                    "type":"Restore",

                    "time":current_time,

                    "status":status

                })

    return events[::-1][:5]

def get_restore_status():

    status = "N/A"

    if os.path.exists("restore_history.log"):

        with open("restore_history.log","r") as file:

            lines=file.readlines()

        for line in reversed(lines):

            if "Status" in line:

                status=line.split(":")[1].strip()

                break

    return status

def get_backup_status():

    try:

        with open("backup_status.txt", "r") as file:
            return file.read().strip()

    except:

        return "IDLE"

@app.route("/")

def home():

    backup_time, backup_size, verification = get_backup_data()

    restore_status = get_restore_status()

    backup_history = get_backup_history()

    total_backups, total_restores, success_rate, total_size = get_statistics()

    restore_history = get_restore_history()

    system_info = get_system_info()

    recent_events = get_recent_events()

    graph_labels = []
    graph_sizes = []

    for backup in backup_history:

        graph_labels.append(backup["time"])

        graph_labels.reverse()
        graph_sizes.reverse()

        size = backup["size"].replace("K", "").replace("KB", "").strip()

        try:
            graph_sizes.append(float(size))
        except:
            graph_sizes.append(0)
  
            graph_labels.reverse()
            graph_sizes.reverse()

    return render_template(

        "index.html",

        last_backup=backup_time,

        backup_size=backup_size,

        last_restore=restore_status,

        verification=verification,

        backup_history=backup_history,

        total_backups=total_backups,
        total_restores=total_restores,
        success_rate=success_rate,
        total_size=total_size,

        restore_history=restore_history,


        system_info=system_info,


        recent_events=recent_events,


        graph_labels=graph_labels,
        graph_sizes=graph_sizes
    )

@app.route("/api/dashboard")
def dashboard_api():

    backup_time, backup_size, verification = get_backup_data()

    restore_status = get_restore_status()

    backup_history = get_backup_history()

    total_backups, total_restores, success_rate, total_size = get_statistics()

    restore_history = get_restore_history()

    system_info = get_system_info()

    recent_events = get_recent_events()

    graph_labels = []
    graph_sizes = []

    for backup in backup_history:

        graph_labels.append(backup["time"])

        size = backup["size"].replace("KB", "").replace("K", "").strip()

        try:
            graph_sizes.append(float(size))
        except:
            graph_sizes.append(0)

    return jsonify({

        "last_backup": backup_time,
        "backup_size": backup_size,
        "backup_status": get_backup_status(),
        "last_restore": restore_status,
        "verification": verification,

        "total_backups": total_backups,
        "total_restores": total_restores,
        "success_rate": success_rate,
        "total_size": total_size,

        "backup_history": backup_history,
        "restore_history": restore_history,

        "system_info": system_info,

        "recent_events": recent_events,

        "graph_labels": graph_labels,
        "graph_sizes": graph_sizes

    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
