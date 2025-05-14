export function listenAppointmentMethodSelects(){
	let userRequests = document.querySelector(".methods__appointments");
	
	Array.from(userRequests.children).forEach(userRequest =>{
		userRequest.addEventListener('click', e =>{
			let requestUrl = getRequestUrl(e.currentTarget.children[1].textContent);
			
			let apiRequestSection = document.getElementById("api-request");
			apiRequestSection.textContent = requestUrl;
			
			sendApiRequest(requestUrl);
		});
	});
}

function getRequestUrl(requestContent){
    switch (requestContent.trim()) {
        case "All appointments":
            return "/api/appointments";
        case "All appointments  (No appointments found)":
            return "/api/appointments/no_content";
        case "Appointment by id":
            return "/api/appointments/3";
        case "Appointment by id  (No appointment found)":
            return "/api/appointments/123321";
    }
}

function sendApiRequest(requestUrl){
    let endpoint = "http://127.0.0.1:5008" + requestUrl;
    let apiResponseSection = document.getElementById("api-response");
    let apiJsonResponsePre = document.getElementById("api-json-response");

    // Remove any existing status code classes
    apiResponseSection.classList.remove(
        'api-response__2--',
        'api-response__3--',
        'api-response__4--',
        'api-response__5--'
    );

    fetch(endpoint)
        .then(response => {
            const statusCodeClass = `api-response__${Math.floor(response.status / 100)}--`;
            apiResponseSection.textContent = `${response.status} ${response.statusText}`;
            apiResponseSection.classList.add(statusCodeClass);
            return response.text();
        })
        .then(data => {
            if (data) { // Check if there's any data in the response body
                try {
                    const jsonData = JSON.parse(data);
                    apiJsonResponsePre.textContent = JSON.stringify(jsonData, null, 2);
                } catch (error) {
                    apiJsonResponsePre.textContent = data;
                }
            } else {
                apiJsonResponsePre.textContent = JSON.stringify({"message": "No users found"}, null, 2); 
            }
        })
        .catch(error => {
            apiResponseSection.textContent = 'Error';
            apiJsonResponsePre.textContent = error.message;
            apiResponseSection.classList.add('api-response__5--'); // Treat fetch errors as 5xx
        });
}