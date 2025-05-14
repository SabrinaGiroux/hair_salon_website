export function fetchReports() {

    let reportButtons = document.querySelectorAll(".methods__reports .method-select")
    let responseContainer = document.querySelector(".json-response")
    let requestUrls = ['/api/reports', '/api/']
    
    reportButtons.forEach((button, index) => {
        button.addEventListener('click', ()=>{
            fetch('/api/reports')
            .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            return response.json();
            })
            .then(reports => {
                // clear response container and display reports json
                const formatted = JSON.stringify(reports, null, 2);
                responseContainer.innerHTML = ''; 
                responseContainer.innerHTML = formatted
            })
            .catch(error => {
            console.error('Error fetching reports:', error);
            });
        })
    })
    
}