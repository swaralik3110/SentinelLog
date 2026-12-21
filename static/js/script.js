// ==================================================
// CHART DATA
// ==================================================

const severityData = JSON.parse(
  document.getElementById("severity-data").textContent,
);

const threatData = JSON.parse(
  document.getElementById("threat-data").textContent,
);

// ==================================================
// ALERT SEVERITY DOUGHNUT CHART
// ==================================================

new Chart(document.getElementById("severityChart"), {
  type: "doughnut",
  data: {
    labels: severityData.map((item) => item[0]),
    datasets: [
      {
        data: severityData.map((item) => item[1]),
        backgroundColor: ["#f87171", "#fbbf24", "#4ade80"],
        borderWidth: 2,
        borderColor: "#151f33",
      },
    ],
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: "bottom",
        labels: {
          color: "#e2e8f0",
          padding: 20,
        },
      },
    },
  },
});

// ==================================================
// THREAT DETECTION BAR CHART
// ==================================================

new Chart(document.getElementById("threatChart"), {
  type: "bar",
  data: {
    labels: threatData.map((item) => item[0]),
    datasets: [
      {
        label: "Number of Alerts",
        data: threatData.map((item) => item[1]),
        backgroundColor: "#38bdf8",
        borderRadius: 6,
      },
    ],
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        labels: { color: "#e2e8f0" },
      },
    },
    scales: {
      x: {
        ticks: { color: "#cbd5e1" },
        grid: { display: false },
      },
      y: {
        beginAtZero: true,
        ticks: {
          color: "#cbd5e1",
          precision: 0,
        },
        grid: { color: "#263650" },
      },
    },
  },
});

// ==================================================
// SEARCH AND SEVERITY FILTER
// ==================================================

const searchInput = document.getElementById("searchInput");
const severityFilter = document.getElementById("severityFilter");
const clearButton = document.getElementById("clearFilters");
const noResults = document.getElementById("noResults");

function filterAlerts() {
  const searchText = searchInput.value.toLowerCase().trim();
  const selectedSeverity = severityFilter.value;

  const alertRows = document.querySelectorAll("#alertsTableBody tr[data-ip]");

  let visibleCount = 0;

  alertRows.forEach((row) => {
    const ip = row.dataset.ip.toLowerCase();
    const type = row.dataset.type.toLowerCase();
    const severity = row.dataset.severity.toUpperCase();

    const matchesSearch = ip.includes(searchText) || type.includes(searchText);

    const matchesSeverity =
      selectedSeverity === "ALL" || severity === selectedSeverity;

    if (matchesSearch && matchesSeverity) {
      row.style.display = "";
      visibleCount++;
    } else {
      row.style.display = "none";
    }
  });

  noResults.style.display = visibleCount === 0 ? "block" : "none";
}

searchInput.addEventListener("input", filterAlerts);
severityFilter.addEventListener("change", filterAlerts);

clearButton.addEventListener("click", function () {
  searchInput.value = "";
  severityFilter.value = "ALL";
  filterAlerts();
});

// ==================================================
// MANUAL DASHBOARD REFRESH
// ==================================================

const refreshButton = document.getElementById("refreshButton");

refreshButton.addEventListener("click", function () {
  refreshButton.textContent = "Refreshing...";
  window.location.reload();
});

// ==================================================
// LAST UPDATED TIME
// ==================================================

const lastUpdated = document.getElementById("lastUpdated");

function updateLastUpdated() {
  lastUpdated.textContent = "Last updated: " + new Date().toLocaleString();
}

updateLastUpdated();

// ==================================================
// BROWSER / WINDOWS NOTIFICATION PERMISSION
// ==================================================

const enableNotificationsButton = document.getElementById(
  "enableNotificationsButton",
);

enableNotificationsButton.addEventListener("click", async function () {
  if (!("Notification" in window)) {
    alert("Your browser does not support notifications.");
    return;
  }

  const permission = await Notification.requestPermission();

  if (permission === "granted") {
    enableNotificationsButton.textContent = "✓ Notifications Enabled";

    new Notification("SentinelLog", {
      body: "Security notifications are now enabled!",
      icon: "https://cdn-icons-png.flaticon.com/512/2913/2913133.png",
    });
  } else {
    alert("Notification permission was not granted.");
  }
});

// ==================================================
// LIVE ALERT NOTIFICATIONS
// ==================================================

const notificationContainer = document.getElementById("notification-container");

let lastSeenAlertId = Number(notificationContainer.dataset.latestAlertId || 0);

let dashboardReloadScheduled = false;

function showNotification(alert) {
  const toast = document.createElement("div");
  toast.className = "toast-notification";

  const heading = document.createElement("h4");
  heading.textContent = "NEW " + alert.severity + " ALERT";

  const type = document.createElement("p");
  type.textContent = "Threat: " + alert.alert_type;

  const ip = document.createElement("p");
  ip.textContent = "Source IP: " + alert.source_ip;

  const description = document.createElement("p");
  description.textContent = alert.description;

  const time = document.createElement("p");
  time.textContent = "Time: " + alert.timestamp;

  toast.append(heading, type, ip, description, time);
  notificationContainer.appendChild(toast);

  if ("Notification" in window && Notification.permission === "granted") {
    new Notification("🛡 SentinelLog - " + alert.severity + " ALERT", {
      body: "Threat: " + alert.alert_type + "\nSource IP: " + alert.source_ip,
      icon: "https://cdn-icons-png.flaticon.com/512/2913/2913133.png",
    });
  }

  setTimeout(function () {
    toast.remove();
  }, 6000);
}

async function checkNewAlerts() {
  try {
    const response = await fetch(`/api/alerts?after_id=${lastSeenAlertId}`);

    if (!response.ok) {
      throw new Error("Could not fetch alerts");
    }

    const data = await response.json();

    if (data.alerts.length > 0) {
      data.alerts.forEach((alert) => {
        showNotification(alert);

        lastSeenAlertId = Math.max(lastSeenAlertId, alert.id);
      });

      if (!dashboardReloadScheduled) {
        dashboardReloadScheduled = true;

        setTimeout(function () {
          window.location.reload();
        }, 6500);
      }
    }
  } catch (error) {
    console.error("Alert checking error:", error);
  }
}

// ==================================================
// IP MONITORING
// ==================================================

const ipSearchInput = document.getElementById("ipSearchInput");
const clearIPSearch = document.getElementById("clearIPSearch");
const ipTableBody = document.getElementById("ipTableBody");
const totalIPs = document.getElementById("totalIPs");
const noIPResults = document.getElementById("noIPResults");

// Display IP addresses in the table

function displayIPs(ips) {
  ipTableBody.innerHTML = "";

  if (ips.length === 0) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");

    cell.colSpan = 5;
    cell.textContent = "No IP addresses observed yet.";

    row.appendChild(cell);
    ipTableBody.appendChild(row);

    return;
  }

  ips.forEach((ip) => {
    const row = document.createElement("tr");
    row.dataset.ip = ip.ip_address;

    const ipCell = document.createElement("td");
    ipCell.textContent = ip.ip_address;

    const firstSeenCell = document.createElement("td");
    firstSeenCell.textContent = ip.first_seen;

    const lastSeenCell = document.createElement("td");
    lastSeenCell.textContent = ip.last_seen;

    const occurrencesCell = document.createElement("td");
    occurrencesCell.textContent = ip.occurrences;

    const statusCell = document.createElement("td");

    const statusBadge = document.createElement("span");
    statusBadge.className = "ip-status " + ip.status.toLowerCase();
    statusBadge.textContent = ip.status;

    statusCell.appendChild(statusBadge);

    row.append(
      ipCell,
      firstSeenCell,
      lastSeenCell,
      occurrencesCell,
      statusCell,
    );

    ipTableBody.appendChild(row);
  });
}

// Fetch IP addresses from backend

async function loadObservedIPs() {
  try {
    const searchText = ipSearchInput.value.trim();

    const response = await fetch(
      `/api/ips?search=${encodeURIComponent(searchText)}`,
    );

    if (!response.ok) {
      throw new Error("Could not fetch IP addresses");
    }

    const data = await response.json();

    displayIPs(data.ips);

    totalIPs.textContent = data.total_ips;

    noIPResults.style.display =
      data.ips.length === 0 && searchText !== "" ? "block" : "none";
  } catch (error) {
    console.error("IP monitoring error:", error);
  }
}

// Search IP addresses

ipSearchInput.addEventListener("input", loadObservedIPs);

// Clear IP search

clearIPSearch.addEventListener("click", function () {
  ipSearchInput.value = "";
  loadObservedIPs();
});

// ==================================================
// ADD IP ADDRESS
// ==================================================

const addIPInput = document.getElementById("addIPInput");
const addIPButton = document.getElementById("addIPButton");
const addIPMessage = document.getElementById("addIPMessage");

function showIPMessage(message, type) {
  addIPMessage.textContent = message;
  addIPMessage.className =
    type === "success" ? "success-message" : "error-message";
}

async function addIPAddress() {
  const ipAddress = addIPInput.value.trim();

  if (!ipAddress) {
    showIPMessage("Please enter an IP address.", "error");
    return;
  }

  addIPButton.disabled = true;
  addIPButton.textContent = "Adding...";

  showIPMessage("", "");

  try {
    const response = await fetch("/api/add-ip", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        ip_address: ipAddress,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Unable to add IP address.");
    }

    showIPMessage(
      data.message ||
        "IP added successfully! Waiting for the monitor to process the logs.",
      "success",
    );

    addIPInput.value = "";

    // Refresh the IP table after the monitor has processed the logs.
    setTimeout(function () {
      loadObservedIPs();
    }, 6000);
  } catch (error) {
    showIPMessage(error.message, "error");
  } finally {
    addIPButton.disabled = false;
    addIPButton.textContent = "+ Add IP Address";
  }
}

// Add IP when button is clicked

addIPButton.addEventListener("click", addIPAddress);

// Also allow Enter key to submit

addIPInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    addIPAddress();
  }
});

// ==================================================
// INITIAL LOAD AND AUTOMATIC UPDATES
// ==================================================

loadObservedIPs();

// Refresh IP list every 5 seconds
setInterval(loadObservedIPs, 5000);

// Check for new alerts every 5 seconds
setInterval(checkNewAlerts, 5000);
