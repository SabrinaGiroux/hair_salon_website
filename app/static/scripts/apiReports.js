export function fetchReports() {

    let reportButtons = document.querySelectorAll(".methods__reports .method-select")
    let responseContainer = document.querySelector(".json-response")
    let requestUrls = ['/api/reports', '/api/reports/no-content', '/api/reports/20', 'api/reports/no-content']
    
    reportButtons.forEach((button, index) => {
        button.addEventListener('click', ()=>{
            fetch(requestUrls[index])
            .then(response => {
            if (!response.ok) {
                responseContainer.innerHTML = response.statusText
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