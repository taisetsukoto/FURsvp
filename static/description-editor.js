(function () {
    'use strict';

    function isPhone() {
        return window.matchMedia('(max-width: 768px)').matches;
    }

    window.bronviteEditorConfig = function (selector, overrides) {
        var phone = isPhone();
        var isDark = document.body.classList.contains('dark-mode');
        var height = 220;
        if (phone) {
            height = Math.max(220, Math.min(340, Math.round(window.innerHeight * 0.38)));
        }
        var config = {
            selector: selector,
            height: height,
            width: '100%',
            menubar: false,
            plugins: 'advlist autolink lists image link charmap anchor searchreplace visualblocks code insertdatetime table help wordcount',
            toolbar: phone
                ? 'undo redo | bold italic | bullist numlist | link image'
                : 'bold italic strikethrough | forecolor backcolor | alignleft aligncenter alignright alignjustify | bullist numlist outdent indent | image code | removeformat',
            branding: false,
            promotion: false,
            license_key: 'gpl',
            automatic_uploads: true,
            file_picker_types: 'image',
            images_reuse_filename: true,
            statusbar: false,
            resize: false,
            skin: isDark ? 'oxide-dark' : 'oxide',
            content_css: isDark ? '/static/tinymce-dark-content.css' : '',
            toolbar_mode: phone ? 'scrolling' : 'wrap',
            toolbar_location: 'top',
            toolbar_sticky: false,
            entity_encoding: 'raw',
            browser_spellcheck: true,
            contextmenu: phone ? false : 'link image table',
            content_style: 'body { font-family: -apple-system, BlinkMacSystemFont, San Francisco, Segoe UI, Roboto, Helvetica Neue, sans-serif; font-size: ' + (phone ? '16px' : '14px') + '; } img { max-width: 100%; height: auto; display: block; margin: 1em auto; }',
            auto_link: true,
            link_default_target: '_blank',
            link_default_rel: 'noopener noreferrer',
            document_base_url: window.location.origin + '/'
        };
        if (overrides) {
            Object.keys(overrides).forEach(function (key) {
                config[key] = overrides[key];
            });
        }
        return config;
    };
})();
