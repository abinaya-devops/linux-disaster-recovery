const ctx = document.getElementById("backupChart");

const backupChart = new Chart(ctx, {

    type: "line",

    data: {
        labels: graphLabels,

        datasets: [{
            label: "Backup Size (KB)",
            data: graphSizes,
            borderColor:"#F97B4F",
            backgroundColor:"rgba(249,123,79,0.15)",
            tension:0.4,
            fill:true
        }]
    },

    options:{
        responsive:true,

        plugins:{
            legend:{
                labels:{
                    color:"#BAD6DA"
                }
            }
        },

        scales:{
            x:{
                ticks:{
                    color:"#BAD6DA"
                }
            },

            y:{
                ticks:{
                    color:"#BAD6DA"
                }
            }
        }
    }

});

let previousLabels = [];
let previousSizes = [];

function updateBackupChart(labels, sizes) {

    const newBackup =
        labels.length !== previousLabels.length;

    backupChart.data.labels = labels;

    backupChart.data.datasets[0].data = sizes;

    if (newBackup) {

        backupChart.update();

        console.log("New Backup Added");

    } else {

        backupChart.update("none");

    }

    previousLabels = [...labels];
    previousSizes = [...sizes];

}
