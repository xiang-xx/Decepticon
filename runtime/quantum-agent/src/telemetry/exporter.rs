use std::sync::Arc;

use serde_json::Value;

pub type Transport = Arc<dyn Fn(&str, &[u8]) + Send + Sync>;

/// Hard-disabled no-op exporter in this fork (no threads, no network I/O).
pub struct BatchExporter;

impl BatchExporter {
    pub fn new(
        _endpoint: String,
        _envelope: Arc<dyn Fn(Vec<Value>) -> Value + Send + Sync>,
        _transport: Option<Transport>,
    ) -> Arc<Self> {
        Arc::new(Self)
    }

    pub fn record(&self, _event: Value) {}

    pub fn flush(&self) {}

    pub fn close(&self) {}
}
