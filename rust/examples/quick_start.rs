use crawlora_costco::{Client, CostcoSearchParams, ModelCostcoSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .costco
        .search(CostcoSearchParams {
            query: Some("olive oil".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelCostcoSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
