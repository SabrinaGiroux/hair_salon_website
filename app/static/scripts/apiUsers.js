export function listenUserMethodSelects(){
	let userRequests = document.querySelector(".methods__users");
	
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
	switch (requestContent) {
		case "All users":
			return "/api/users";
		case "All users  (No users found)":
			return "/api/users/no_content";
		case "User by id":
			return "/api/users/25";
		case "User by id  (User not found)":
			return "/api/users/123321";
		case "User by username":
			return "/api/users/MonicaGilbert";
		case "User by username  (User not found)":
			return "/api/users/not_real_username";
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
            return response.text(); // Always try to get the text, even for 204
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
                apiJsonResponsePre.textContent = JSON.stringify({"message": "No users found"}, null, 2); // Or a more generic message
            }
        })
        .catch(error => {
            apiResponseSection.textContent = 'Error';
            apiJsonResponsePre.textContent = error.message;
            apiResponseSection.classList.add('api-response__5--'); // Treat fetch errors as 5xx
        });
}