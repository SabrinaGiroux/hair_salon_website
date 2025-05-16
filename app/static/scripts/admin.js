export function setupTabs() {
    let tabs = document.querySelectorAll('.tab')
    let tab_buttons = document.querySelectorAll(".tab-button")

    // by default, have client tab showing when page is opened
    tab_buttons[0].classList.add('selected');
    tabs[0].classList.add('active');
    
    tab_buttons.forEach(button=>{
        button.addEventListener('click', (event)=>{
            hide_tabs()
            let currentTab = document.getElementById("tab-"+event.currentTarget.id)
            currentTab.classList.add('active');
            button.classList.add('selected');
        
        })
    })
    
    function hide_tabs(){
        tabs.forEach((tab)=>{
            tab.classList.remove('active');
        })
        tab_buttons.forEach(button=>{
            button.classList.remove('selected');
        })
    }    
} 

export function sortAdminPanel(){
    // Get headers that are allowed to be sorted
    const sortableHeaders = Array.from(document.querySelectorAll("th")).filter(th => {
        const div = th.querySelector(".sortable-header");
        if (!div) 
            return false;
        else 
            return true;
    });


    const tableBody = document.querySelector("tbody")

    sortableHeaders.forEach((header, columnIndex)=>{
        // Get arrows for each header
        const arrowUp = header.querySelector('.arrow-up');
        const arrowDown = header.querySelector('.arrow-down');

        header.addEventListener('click', (e)=> {
            if (e.target != arrowUp && e.target != arrowDown){
                return;
            }

            const sortDirection = (e.target == arrowUp) ? 'asc' : 'desc';
            const rows = Array.from(tableBody.querySelectorAll('tr'));

            rows.sort((row1, row2) => {
                // Get the cell text content for both rows and columnIndex
                const cellA = row1.children[columnIndex].textContent.trim();
                const cellB = row2.children[columnIndex].textContent.trim();

                // If the content is an ineteger, parse it as a number
                const numA = parseFloat(cellA) || cellA;
                const numB = parseFloat(cellB) || cellB;

                // Compare the values based on the direction
                if (sortDirection === 'asc') {
                    return (numA > numB) ? 1 : (numA < numB) ? -1 : 0;
                } else {
                    return (numA < numB) ? 1 : (numA > numB) ? -1 : 0;
                }
            });

            // Remove existing rows
            while (tableBody.firstChild) {
                tableBody.removeChild(tableBody.firstChild);
            }

            // Append the sorted rows
            rows.forEach(row => tableBody.appendChild(row));

        })
    })
}