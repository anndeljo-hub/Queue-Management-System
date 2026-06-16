frappe.pages['queue-display'].on_page_load = function(wrapper) {

    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Queue Display',
        single_column: true
    });

    let container = $(`
        <div style="
            padding:20px;
            font-size:18px;
            font-family:DM Sans,sans-serif;
        "></div>
    `).appendTo(page.body);

    let langSelector = $(`
        <div style="margin-bottom:15px;">
            <label><b>Select Language:</b></label>
            <select id="lang-select" style="padding:5px;font-size:16px;">
                <option value="en">English</option>
                <option value="ml">Malayalam</option>
                <option value="ms">Malay</option>
            </select>
        </div>
    `).prependTo(page.body);

    let selectedLanguage = "en";

    $("#lang-select").on("change", function() {
        selectedLanguage = $(this).val();
    });

    let lastAnnouncements = {};
    let voices = [];

    function loadVoices() {
        voices = speechSynthesis.getVoices();
    }

    loadVoices();
    speechSynthesis.onvoiceschanged = loadVoices;

    function getVoice(lang) {

        if (!voices.length) return null;

        let map = {
            en: ["en"],
            ml: ["ml"],
            ms: ["ms"]
        };

        let langs = map[lang] || ["en"];

        for (let l of langs) {
            let v = voices.find(v =>
                v.lang.toLowerCase().includes(l)
            );
            if (v) return v;
        }

        return voices.find(v => v.lang.includes("en")) || voices[0];
    }

    function buildAnnouncement(token, counter, lang) {

        if (lang === "ml") {
            return `ടോക്കൺ ${token}. കൗണ്ടർ ${counter}.`;
        }

        if (lang === "ms") {
            return `Nombor ${token}. Kaunter ${counter}.`;
        }

        return `Token number ${token}. Counter number ${counter}.`;
    }

    function speak(token, counter, lang) {

        speechSynthesis.cancel();

        let msg = new SpeechSynthesisUtterance(
            buildAnnouncement(token, counter, lang)
        );

        msg.voice = getVoice(lang);
        msg.rate = 0.85;
        msg.pitch = 1;
        msg.volume = 1;

        speechSynthesis.speak(msg);
    }

    function render(data) {

        container.empty();

        if (!data.length) {
            container.html("<div>No counters found</div>");
            return;
        }

        data.forEach(row => {

            container.append(`
                <div style="
                    padding:20px;
                    margin:5px 0;
                    border:1px solid #4a90e2;
                    border-radius:8px;
                    display:flex;
                    justify-content:space-between;
                ">
                    <div><b>Counter ${row.counter}</b></div>

                    <div style="font-size:22px;font-weight:bold;">
                        ${row.token || "--"}
                    </div>

                    <div style="color:${row.status === 'Busy' ? 'green' : 'gray'};">
                        ${row.status}
                    </div>
                </div>
            `);
        });
    }

    function refresh() {

        frappe.call({
            method: "qms.qms.page.queue_display.queue_display.get_counter_status",
            callback: function(r) {

                let data = r.message || [];

                data.forEach(row => {

                    if (
                        row.token &&
                        row.status === "Busy" &&
                        lastAnnouncements[row.counter] !== row.token
                    ) {
                        speak(row.token, row.counter, selectedLanguage);
                        lastAnnouncements[row.counter] = row.token;
                    }
                });

                render(data);
            }
        });
    }

    refresh();
    setInterval(refresh, 3000);
};