const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

test('submitting the static form prevents navigation and clears user input', () => {
    const source = fs.readFileSync(path.join(__dirname, '../js/complemento.js'), 'utf8');
    const status = {};
    let submit;
    let clears = 0;
    let prevents = 0;
    const form = {
        addEventListener(name, handler) {
            assert.equal(name, 'submit');
            submit = handler;
        },
        reset() { clears++; },
    };
    const elements = { contato: form, 'contato-status': status };
    vm.runInNewContext(source, {
        document: { getElementById: (id) => elements[id] },
    });
    submit({ preventDefault() { prevents++; } });

    assert.equal(prevents, 1);
    assert.equal(clears, 1);
    assert.match(status.textContent, /Simulação concluída/);
});
