let warningSection = document.querySelector(".user-profile .warning");

//check if all profile fields are filled
export function checkProfileFields() {
	let profileComplete = true;
	let profileFormInputs = document.querySelectorAll(".user-profile .profile-form .input-label input");
	profileFormInputs.forEach(input => {
		if (input.type === "file" || input.name === "profile_image") return;

		if(input.value === "" || input.value === null || input.value === undefined) {
			profileComplete = false;
		}
	});

	if (profileComplete) {
		warningSection.style.display = "none";
	} else {
		warningSection.innerHTML = "Please fill in all the fields to complete your profile. <br> Until your account is not complete, you cannot do any actions.";
		warningSection.style.display = "block";
	}
}

// check if phone number has a valid format
export function checkPhoneNumber(e, form) {
	e.preventDefault();
	const phoneRegexPattern = /^(?:\(\d{3}\)|\d{3})[- ]?\d{3}[- ]?\d{4}$/;

	let phoneInputValue = document.querySelector(".user-profile #phone_number").value;

	if (phoneRegexPattern.test(phoneInputValue)) {
        warningSection.textContent = "";
        warningSection.style.display = "none";
        form.requestSubmit();
    } else {
        warningSection.innerHTML = "Please enter a valid phone number. <br> (123) 456-7890  or  123-456-7890  or 123 456 7890";
        warningSection.style.display = "block";
    }
}