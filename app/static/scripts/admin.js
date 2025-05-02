export function setupTabs() {
    let tabs = document.querySelectorAll('.tab')
    let tab_buttons = document.querySelectorAll(".tab-button")
    
    tab_buttons.forEach(button=>{
        button.addEventListener('click', (event)=>{
            hide_tabs()
            let currentTab = document.getElementById("tab-"+event.currentTarget.id)
            currentTab.style.display='flex' 
        })
    })
    
    function hide_tabs(){
        tabs.forEach((tab)=>{
            tab.style.display='none' 
        })
    }    
} 

export function toggleBlockButton(){
    const button = document.querySelector(".block-button");

}
