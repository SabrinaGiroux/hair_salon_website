export function expandServices(e){
	// hide expand arrow
	e.target.style.display = 'none';

	// display minimize arrow
	let minimizeServicesBtn = document.querySelector(".input-label__services .minimize");
	minimizeServicesBtn.style.display = 'block'

	// display list of services
	let servicesList = document.querySelector('.input-label--services__list');
	servicesList.style.display = 'block';
	
}

export function minimizeServices(e){
	// hide minimize arrow
	e.target.style.display = 'none';

	// display expand arrow
	let expandServicesBtn = document.querySelector(".input-label__services .expand")
	expandServicesBtn.style.display = 'block'

	// hide list of services
	let servicesList = document.querySelector('.input-label--services__list');
	servicesList.style.display = 'none';
	
}