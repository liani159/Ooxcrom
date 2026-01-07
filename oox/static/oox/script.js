document.addEventListener("DOMContentLoaded", () => {
const dropZone = document.getElementById("drop-zone");
const fileInput = document.querySelector("input[type='file']");
const fileList = document.getElementById("file-list");

dropZone.addEventListener("click", () => {
    fileInput.click();
});

dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("dragover");

    if (e.dataTransfer.files.length > 0) {
        fileInput.files = e.dataTransfer.files;
    }
});

//--------------

// Empêche le comportement par défaut (ouverture du fichier)
["dragover", "drop"].forEach(eventName => {
    dropZone.addEventListener(eventName, e => e.preventDefault());
});

// Quand on drop un fichier
dropZone.addEventListener("drop", (e) => {
    const files = e.dataTransfer.files;

    fileList.innerHTML = ""; // reset

    for (let file of files) {
        const li = document.createElement("li");
        li.textContent = file.name;
        fileList.appendChild(li);
    }
});


const resultDiv = document.querySelector(".result_prompt");

function getCSRFToken() {
    return document.querySelector('[name=csrfmiddlewaretoken]').value;
}

/* UPLOAD PDF */
document.getElementById("upload-form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(e.target);
    formData.append("action", "upload");

    const response = await fetch("", {
        method: "POST",
        headers: {
            "X-CSRFToken": getCSRFToken(),
        },
        body: formData
    });

    const data = await response.json();

    if (data.message) {
        resultDiv.innerHTML = `<div class="alert alert-success">${data.message}</div>`;
    }
});

/* QUESTION RAG */
document.getElementById("question-form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(e.target);
    formData.append("action", "ask");

    const response = await fetch("", {
        method: "POST",
        headers: {
            "X-CSRFToken": getCSRFToken(),
        },
        body: formData
    });

    const data = await response.json();

    if (data.error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
    }

    if (data.answer) {
        
        resultDiv.innerHTML += `
            <div class="card p-3 mt-2">
                <p><strong>Question :</strong> ${data.question}</p>
                <p><strong>Réponse :</strong> ${data.answer}</p>
            </div>
        `;
    }
});

//pdf preview
const pdfPreview = document.getElementById("pdf-preview");

function showPDFPreview(file) {
    pdfPreview.classList.add("active");
    pdfPreview.innerHTML = `
        <span class="pdf-icon">📄</span>
        <span class="pdf-name">${file.name}</span>
    `;
}

fileInput.addEventListener("change", () => {
    if (fileInput.files.length > 0) {
        showPDFPreview(fileInput.files[0]);
    }
});

dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("dragover");

    if (e.dataTransfer.files.length > 0) {
        fileInput.files = e.dataTransfer.files;
        showPDFPreview(e.dataTransfer.files[0]);
    }
});

//fix header on scrolling
window.onscroll = function() {myFunction()};

var header = document.getElementById("myheader");
var sticky = header.offsetTop;

function myFunction() {
  if (window.pageYOffset > sticky) {
    header.classList.add("sticky");
  } else {
    header.classList.remove("sticky");
  }
}
});