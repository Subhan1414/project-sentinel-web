// app/static/js/dashboard.js
class SecurityDashboard {
    constructor() {
        this.cpuData = [];
        this.memoryData = [];
        this.maxDataPoints = 20;
        this.cpuChart = null;
        this.memoryChart = null;
        this.initCharts();
        this.startLiveUpdates();
    }

    initCharts() {
        // CPU Usage Chart
        const cpuCtx = document.getElementById('cpuChart').getContext('2d');
        this.cpuChart = new Chart(cpuCtx, {
            type: 'line',
            data: {
                labels: Array(this.maxDataPoints).fill(''),
                datasets: [{
                    label: 'CPU Usage (%)',
                    data: Array(this.maxDataPoints).fill(0),
                    borderColor: '#0dcaf0',
                    backgroundColor: 'rgba(13, 202, 240, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        grid: { color: 'rgba(255, 255, 255, 0.1)' }
                    },
                    x: { display: false }
                }
            }
        });

        // Memory Usage Chart
        const memoryCtx = document.getElementById('memoryChart').getContext('2d');
        this.memoryChart = new Chart(memoryCtx, {
            type: 'line',
            data: {
                labels: Array(this.maxDataPoints).fill(''),
                datasets: [{
                    label: 'Memory Usage (%)',
                    data: Array(this.maxDataPoints).fill(0),
                    borderColor: '#ffc107',
                    backgroundColor: 'rgba(255, 193, 7, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        grid: { color: 'rgba(255, 255, 255, 0.1)' }
                    },
                    x: { display: false }
                }
            }
        });
    }

    updateCharts(cpu, memory) {
        this.cpuData.push(cpu);
        this.memoryData.push(memory);

        if (this.cpuData.length > this.maxDataPoints) {
            this.cpuData.shift();
            this.memoryData.shift();
        }

        this.cpuChart.data.datasets[0].data = this.cpuData;
        this.memoryChart.data.datasets[0].data = this.memoryData;
        
        this.cpuChart.update('none');
        this.memoryChart.update('none');
    }

    async updateDashboard() {
        try {
            const response = await fetch('/api/system-stats');
            const data = await response.json();

            if (data.error) {
                console.error('Server error:', data.error);
                return;
            }

            // Update metrics
            document.getElementById('cpu-usage').textContent = `${data.cpu_percent}%`;
            document.getElementById('memory-usage').textContent = `${data.memory_percent}%`;
            document.getElementById('disk-usage').textContent = `${data.disk_percent}%`;
            document.getElementById('network-conns').textContent = data.network_connections;

            // Update progress bars
            document.getElementById('cpu-progress').style.width = `${data.cpu_percent}%`;
            document.getElementById('memory-progress').style.width = `${data.memory_percent}%`;
            document.getElementById('disk-progress').style.width = `${data.disk_percent}%`;

            // Update charts
            this.updateCharts(data.cpu_percent, data.memory_percent);

            // Update uptime
            if (data.boot_time) {
                const uptime = Math.floor((Date.now() / 1000) - data.boot_time);
                const hours = Math.floor(uptime / 3600);
                const minutes = Math.floor((uptime % 3600) / 60);
                const seconds = uptime % 60;
                document.getElementById('uptime').textContent = 
                    `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
            }

        } catch (error) {
            console.error('Error fetching system stats:', error);
        }
    }

    startLiveUpdates() {
        this.updateDashboard();
        setInterval(() => this.updateDashboard(), 2000);
    }
}

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', () => {
    new SecurityDashboard();
});