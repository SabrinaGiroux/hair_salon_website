export function filterAppointments(){
	let statusFilter = document.querySelectorAll(".filter-type__status input[type='checkbox']");
	let specialistsFilter = document.querySelectorAll(".filter-type__specialists input[type='checkbox']");
	let dateFilter = document.querySelectorAll(".filter-type__date input");
}

export function sortAppointments() {
    const tableHeaders = document.querySelectorAll('thead th');
    const tbody = document.querySelector('tbody');

    tableHeaders.forEach((header, columnIndex) => {
        const sortArrows = header.querySelector('.sort-arrows');

        const arrowUp = sortArrows.querySelector('.arrow-up');
        const arrowDown = sortArrows.querySelector('.arrow-down');

        header.addEventListener('click', (e) => {
			// only take into account if user click on arrows
			if (e.target != arrowUp && e.target != arrowDown) {
				return;
			}
			
            const sortDirection = (e.target == arrowUp) ? 'asc' : 'desc';
            const rows = Array.from(tbody.querySelectorAll('tr'));

            // Sort the rows based on the content of the clicked column
            rows.sort((rowA, rowB) => {

				//handle date column
				const dateA = new Date(rowA.querySelectorAll('td')[columnIndex].textContent.trim());
				const dateB = new Date(rowB.querySelectorAll('td')[columnIndex].textContent.trim());

				//handle time column
				const timeValueA = rowA.querySelectorAll('td')[columnIndex].textContent.trim();
				const timeValueB = rowB.querySelectorAll('td')[columnIndex].textContent.trim();

				// Split the time value into time and meridiem (e.g "10:30 AM" => ["10:30", "AM"])
				const [timeA, meridiemA] = timeValueA.split(' ');
				const [timeB, meridiemB] = timeValueB.split(' ');

				// Split the time into hours and minutes
				const [hoursA, minutesA] = timeA.split(':');
				const [hoursB, minutesB] = timeB.split(':');

				// Convert to 24-hour format
				let hour24A = parseInt(hoursA) + (meridiemA === 'PM' && parseInt(hoursA) !== 12 ? 12 : 0);
				let hour24B = parseInt(hoursB) + (meridiemB === 'PM' && parseInt(hoursB) !== 12 ? 12 : 0);

				//Convert time to decimal
				const decimalTimeA = parseFloat(hour24A) + (parseFloat(minutesA) / 60);
				const decimalTimeB = parseFloat(hour24B) + (parseFloat(minutesB) / 60);

				// Compare the values based on the sort direction
				if (sortDirection === 'asc') {
					if (columnIndex === 0) { // Date column
						return dateA - dateB;
					} else if (columnIndex === 1) { // Time column
						return decimalTimeA - decimalTimeB;
					}
					return rowA.cells[columnIndex].textContent.localeCompare(rowB.cells[columnIndex].textContent);
				} else if (sortDirection === 'desc') {
					if (columnIndex === 0) { // Date column
						return dateB - dateA;
					} else if (columnIndex === 1) { // Time column
						return decimalTimeB - decimalTimeA;
					}
					return rowB.cells[columnIndex].textContent.localeCompare(rowA.cells[columnIndex].textContent);
				}
			
            });

            // Remove existing rows
            while (tbody.firstChild) {
                tbody.removeChild(tbody.firstChild);
            }

            // Append the sorted rows
            rows.forEach(row => tbody.appendChild(row));
        });
    });
}