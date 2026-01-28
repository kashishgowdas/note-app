const notesContainer = document.getElementById("notesContainer");
const modal = document.getElementById("noteModal");

const addBtn = document.getElementById("addNoteBtn");
const closeBtn = document.getElementById("closeModalBtn");
const saveBtn = document.getElementById("saveNoteBtn");

addBtn.onclick = () => modal.classList.add("active");
closeBtn.onclick = () => modal.classList.remove("active");

function formatDate(isoString) {
  if (!isoString) return "";

  const d = new Date(isoString);
  if (isNaN(d.getTime())) return "";

  return d.toLocaleString(undefined, {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit"
  });
}

function tagClass(tag) {
  return `tag-${tag}`;
}

async function loadNotes() {
  const res = await fetch("/notes");

  if (res.status === 401) {
    window.location.href = "/";
    return;
  }

  const notes = await res.json();
  notesContainer.innerHTML = "";

  notes.forEach(note => {
    notesContainer.innerHTML += `
      <div class="note-card">
        <h4>${note.title}</h4>
        <p>${note.content}</p>

        <div class="note-footer">
          <span class="note-tag ${tagClass(note.tag)}">
            ${note.tag}
          </span>

          <span class="note-date">
            ${formatDate(note.date)}
          </span>

          <button class="delete-btn"
            onclick="deleteNote(${note.id})">
            Delete
          </button>
        </div>
      </div>
    `;
  });
}

async function deleteNote(id) {
  await fetch(`/notes/${id}`, { method: "DELETE" });
  loadNotes();
}

saveBtn.onclick = async () => {
  await fetch("/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: noteTitle.value,
      content: noteContent.value,
      tag: noteTag.value
    })
  });

  noteTitle.value = "";
  noteContent.value = "";
  modal.classList.remove("active");
  loadNotes();
};

loadNotes();
